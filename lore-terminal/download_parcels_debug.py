import os
import requests
import time
import concurrent.futures
import random

# Configuration
SAVE_DIR = "images/parcels"
IPFS_CID = "bafybeiexd3lj53j4gpm7rcvnvprlfaa5kqj7bi4zlh4tlj5og23j6fyese"
GATEWAYS = [
    "https://ipfs.io/ipfs/",
    "https://cloudflare-ipfs.com/ipfs/",
    "https://gateway.pinata.cloud/ipfs/",
    "https://dweb.link/ipfs/"
]

START_ID = 1
END_ID = 10000
MAX_WORKERS = 5 # Don't be too aggressive to avoid rate limits

def download_image(nft_id):
    filename = f"{nft_id}.png"
    filepath = os.path.join(SAVE_DIR, filename)
    
    # Skip if already exists
    if os.path.exists(filepath):
        return f"Skipped {nft_id}"

    # Try gateways
    for gateway in GATEWAYS:
        url = f"{gateway}{IPFS_CID}/{filename}"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                return f"Downloaded {nft_id}"
            elif response.status_code == 429:
                time.sleep(1) # Backoff slightly
                continue
        except Exception as e:
            print(f"Error for {nft_id} on {gateway}: {e}")
            continue
    
    return f"Failed {nft_id}"

def main():
    if not os.path.exists(SAVE_DIR):
        os.makedirs(SAVE_DIR)
        
    print(f"🚀 Starting download of {END_ID - START_ID + 1} images to {SAVE_DIR}...")
    
    # Use ThreadPoolExecutor for parallel downloads
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = [executor.submit(download_image, i) for i in range(START_ID, END_ID + 1)]
        
        count = 0
        total = len(futures)
        
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            count += 1
            if count % 50 == 0:
                print(f"Progress: {count}/{total} ({result})", end="\r")

    print(f"\n✅ Download complete (or attempted). Check {SAVE_DIR} for files.")

if __name__ == "__main__":
    main()
