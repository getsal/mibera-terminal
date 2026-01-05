import sqlite3
import json
import collections

DB_PATH = "data/mibera.db"

# List of trait columns to analyze
TRAIT_COLUMNS = [
    "background", "body", "shirt", "face_accessory", "eyes", "hair", 
    "mouth", "eyebrows", "tattoo", "earrings", "glasses", "hat", 
    "mask", "item", "drug", "swag_rank", "archetype", 
    "ancestor", "time_period", "sun_sign", "moon_sign", "ascending_sign", "element"
]

def get_db_connection():
    return sqlite3.connect(DB_PATH)

def analyze_traits():
    conn = get_db_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    print("# Mibera Trait Analysis Report\n")
    
    # 1. Total Count
    cursor.execute("SELECT COUNT(*) FROM nfts")
    total_count = cursor.fetchone()[0]
    print(f"**Total NFTs Analyzed**: {total_count}\n")
    
    if total_count == 0:
        print("⚠️ No data found in database. Please run `fetch_ipfs.py` first.")
        return

    # 2. Trait Distribution
    print("## Trait Distributions\n")
    
    for col in TRAIT_COLUMNS:
        print(f"### {col.replace('_', ' ').title()}")
        print("| Value | Count | Percentage |")
        print("|---|---|---|")
        
        cursor.execute(f"SELECT {col}, COUNT(*) as count FROM nfts GROUP BY {col} ORDER BY count DESC")
        rows = cursor.fetchall()
        
        unique_count_for_col = 0
        
        for row in rows:
            value = row[col] if row[col] else "(None)"
            count = row['count']
            percentage = (count / total_count) * 100
            print(f"| {value} | {count} | {percentage:.2f}% |")
            
            if count == 1:
                unique_count_for_col += 1
        
        print(f"\n*Unique (1/1) values in this category: {unique_count_for_col}*\n")

    # 3. Hidden 1/1s (Items appearing exactly once across all trait categories)
    print("## Potential Hidden 1/1s")
    print("Listing traits that appear exactly ONCE in the entire collection:\n")
    
    for col in TRAIT_COLUMNS:
        cursor.execute(f"SELECT id, name, {col} FROM nfts WHERE {col} IN (SELECT {col} FROM nfts GROUP BY {col} HAVING COUNT(*) = 1)")
        rows = cursor.fetchall()
        
        if rows:
            print(f"### Unique {col.replace('_', ' ').title()}")
            for row in rows:
                print(f"- **#{row['id']}** ({row['name']}): {row[col]}")
            print("")

    conn.close()

if __name__ == "__main__":
    analyze_traits()
