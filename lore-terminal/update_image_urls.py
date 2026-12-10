import sqlite3
import os

DB_PATH = "data/mibera.db"

# URL Patterns identified
PARCEL_BASE_URL = "https://ipfs.io/ipfs/bafybeiexd3lj53j4gpm7rcvnvprlfaa5kqj7bi4zlh4tlj5og23j6fyese/{}.png"
MILADY_BASE_URL = "https://d163aeqznbc6js.cloudfront.net/images/fractures/miladies/images/{}.png"

def get_db_connection():
    return sqlite3.connect(DB_PATH)

def update_urls():
    if not os.path.exists(DB_PATH):
        print(f"Error: {DB_PATH} not found.")
        return

    conn = get_db_connection()
    cursor = conn.cursor()

    print("🚀 Starting image URL update...")

    # We can do this in a single batch update or a loop. 
    # Since we need to construct the URL for each ID, a simple loop with transaction is fine.
    # Actually, we can just assume IDs 1-10000 exist or update wherever ID matches.
    
    # Using a transaction for speed
    try:
        cursor.execute("BEGIN TRANSACTION;")
        
        # We will iterate through all existing NFTs in the DB
        cursor.execute("SELECT id FROM nfts")
        rows = cursor.fetchall()
        
        count = 0
        for row in rows:
            nft_id = row[0]
            
            parcel_url = PARCEL_BASE_URL.format(nft_id)
            milady_url = MILADY_BASE_URL.format(nft_id)
            
            cursor.execute("""
                UPDATE nfts 
                SET image_parcel = ?, image_milady = ?
                WHERE id = ?
            """, (parcel_url, milady_url, nft_id))
            
            count += 1
            if count % 1000 == 0:
                print(f"Processed {count} records...", end="\r")
        
        conn.commit()
        print(f"\n✅ Successfully updated image URLs for {count} NFTs.")
        
    except Exception as e:
        conn.rollback()
        print(f"\n❌ Error updating URLs: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    update_urls()
