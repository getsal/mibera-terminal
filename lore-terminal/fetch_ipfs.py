import sqlite3
import requests
import json
import time
import os
import sys

# Configuration
DB_PATH = "data/mibera.db"
IPFS_CID = "bafybeib3qubk5sxdskvzfiamq4dbmqchooqvhpjox7tx3bgfqvg7aalmdm"
GATEWAYS = [
    "https://ipfs.io/ipfs/",
    "https://cloudflare-ipfs.com/ipfs/",
    "https://gateway.pinata.cloud/ipfs/"
]

START_ID = int( os.environ.get("START_ID", 1) )
END_ID = int( os.environ.get("END_ID", 10000) )
BATCH_SIZE = 50

def get_db_connection():
    return sqlite3.connect(DB_PATH)

def fetch_metadata(nft_id, gateway_index=0):
    """Fetch metadata for a single NFT from IPFS."""
    if gateway_index >= len(GATEWAYS):
        return None
    
    base_url = GATEWAYS[gateway_index]
    url = f"{base_url}{IPFS_CID}/{nft_id}"
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 429: # Rate limited
            time.sleep(2)
            return fetch_metadata(nft_id, gateway_index) # Retry same gateway
        else:
            # Try next gateway on 404 or 5xx
            return fetch_metadata(nft_id, gateway_index + 1)
    except requests.exceptions.RequestException:
        # Try next gateway on network error
        return fetch_metadata(nft_id, gateway_index + 1)

def parse_attributes(attributes_list):
    """Convert attributes list to a flat dictionary."""
    traits = {}
    for attr in attributes_list:
        trait_type = attr.get("trait_type", "").lower().replace(" ", "_")
        value = attr.get("value")
        traits[trait_type] = value
    return traits

def upsert_nft(conn, nft_id, data):
    """Insert or update NFT data in the database."""
    cursor = conn.cursor()
    
    traits = parse_attributes(data.get("attributes", []))
    
    # Map traits to schema columns
    # Note: Column names in DB must match keys here
    columns = [
        "id", "name", "description", "image_final", "ipfs_uri", "raw_metadata",
        "background", "body", "shirt", "face_accessory", "eyes", "hair", 
        "mouth", "eyebrows", "tattoo", "earrings", "glasses", "hat", 
        "mask", "item", "drug", "swag_rank", "swag_score", "archetype", 
        "ancestor", "time_period", "birthday", "birth_coordinates", 
        "sun_sign", "moon_sign", "ascending_sign", "element"
    ]
    
    # Prepare values
    values = [
        nft_id,
        data.get("name"),
        data.get("description"),
        data.get("image"),
        f"ipfs://{IPFS_CID}/{nft_id}",
        json.dumps(data)
    ]
    
    # Add trait values
    for col in columns[6:]: # Traits start from index 6
        values.append(traits.get(col))
        
    placeholders = ",".join(["?"] * len(columns))
    col_names = ",".join(columns)
    
    sql = f"""
    INSERT INTO nfts ({col_names}) VALUES ({placeholders})
    ON CONFLICT(id) DO UPDATE SET
        name=excluded.name,
        description=excluded.description,
        image_final=excluded.image_final,
        updated_at=CURRENT_TIMESTAMP
        -- We could update all traits too, but usually metadata is immutable
    """
    
    # Dynamically build UPDATE clause for all fields if needed, 
    # but for now simple update is fine. 
    # Actually, to be safe, let's update everything on conflict to ensure corrections.
    update_clause = ", ".join([f"{col}=excluded.{col}" for col in columns if col != "id"])
    sql = f"INSERT INTO nfts ({col_names}) VALUES ({placeholders}) ON CONFLICT(id) DO UPDATE SET {update_clause}, updated_at=CURRENT_TIMESTAMP"

    cursor.execute(sql, values)

def main():
    if not os.path.exists("data"):
        os.makedirs("data")
        
    # Check if DB exists, if not initialize
    if not os.path.exists(DB_PATH):
        print("Initializing database...")
        import setup_db
        setup_db.main()

    conn = get_db_connection()
    
    print(f"🚀 Starting metadata fetch for IDs {START_ID} to {END_ID}...")
    
    success_count = 0
    error_count = 0
    
    for i in range(START_ID, END_ID + 1):
        # Progress indication
        if (i - START_ID) % 10 == 0:
            print(f"Processing ID {i}...", end="\r")
            
        data = fetch_metadata(i)
        
        if data:
            try:
                upsert_nft(conn, i, data)
                success_count += 1
            except Exception as e:
                print(f"\n❌ Error inserting ID {i}: {e}")
                error_count += 1
        else:
            print(f"\n⚠️ Failed to fetch metadata for ID {i}")
            error_count += 1
            
        # Limit commit frequency for speed
        if i % BATCH_SIZE == 0:
            conn.commit()
            
    conn.commit()
    conn.close()
    
    print(f"\n✅ Completed! Success: {success_count}, Errors: {error_count}")

if __name__ == "__main__":
    main()
