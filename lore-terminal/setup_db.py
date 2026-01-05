import sqlite3
import os

DB_PATH = "data/mibera.db"

def create_connection():
    """Create a database connection to the SQLite database."""
    try:
        conn = sqlite3.connect(DB_PATH)
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
    return None

def create_tables(conn):
    """Create tables."""
    cursor = conn.cursor()
    
    # NFT Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS nfts (
        id INTEGER PRIMARY KEY,
        name TEXT,
        description TEXT,
        
        -- Traits
        background TEXT,
        body TEXT,
        shirt TEXT,
        face_accessory TEXT,
        eyes TEXT,
        hair TEXT,
        mouth TEXT,
        eyebrows TEXT,
        tattoo TEXT,
        earrings TEXT,
        glasses TEXT,
        hat TEXT,
        mask TEXT,
        item TEXT,
        drug TEXT,
        swag_rank TEXT,
        swag_score INTEGER,
        archetype TEXT,
        ancestor TEXT,
        time_period TEXT,
        birthday TEXT,
        birth_coordinates TEXT,
        sun_sign TEXT,
        moon_sign TEXT,
        ascending_sign TEXT,
        element TEXT,
        
        -- Images (URLs)
        image_final TEXT,
        image_parcel TEXT,
        image_milady TEXT,
        image_reveal_1 TEXT,
        image_reveal_2 TEXT,
        image_reveal_3 TEXT,
        image_reveal_4 TEXT,
        image_reveal_5 TEXT,
        image_reveal_6 TEXT,
        
        -- Metadata
        ipfs_uri TEXT,
        raw_metadata TEXT,  -- JSON dump for backup
        
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    # Indexes
    indexes = [
        "CREATE INDEX IF NOT EXISTS idx_shirt ON nfts(shirt);",
        "CREATE INDEX IF NOT EXISTS idx_swag_rank ON nfts(swag_rank);",
        "CREATE INDEX IF NOT EXISTS idx_ancestor ON nfts(ancestor);",
        "CREATE INDEX IF NOT EXISTS idx_background ON nfts(background);",
        "CREATE INDEX IF NOT EXISTS idx_birthday ON nfts(birthday);",
        "CREATE INDEX IF NOT EXISTS idx_time_period ON nfts(time_period);"
    ]
    
    for idx_sql in indexes:
        cursor.execute(idx_sql)

    # Narrative Groups Table (Phase 2+)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS narrative_groups (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        description TEXT,
        lore_text TEXT,
        filter_query TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    conn.commit()
    print("✅ Database tables and indexes created successfully.")

def main():
    if not os.path.exists("data"):
        os.makedirs("data")
        
    conn = create_connection()
    if conn:
        create_tables(conn)
        conn.close()
    else:
        print("Error! Cannot create the database connection.")

if __name__ == '__main__':
    main()
