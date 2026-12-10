import csv
import sqlite3
import os

DB_PATH = "data/mibera.db"
CSV_PATH = "data/traits.csv"

def get_db_connection():
    return sqlite3.connect(DB_PATH)

def map_csv_row_to_db_params(row):
    """
    Maps a CSV row (dict) to the database parameters for the nfts table.
    Retruns a dict suitable for sql execution.
    """
    # Keys in CSV might be 'face accessory' but DB needs 'face_accessory'
    # Also 'swag rank' -> 'swag_rank', 'swag score' -> 'swag_score', 'time period' -> 'time_period'
    # 'birth coordinates' -> 'birth_coordinates', 'sun sign' -> 'sun_sign', 'moon sign' -> 'moon_sign', 'ascending sign' -> 'ascending_sign'
    
    if not row.get("ID") or row["ID"].strip() == "":
        return None

    # Helper to safely get value or None
    def get_val(key):
        val = row.get(key)
        if val is None or val == "":
            return None
        return val.strip()

    # Mapping
    params = {
        "id": int(row["ID"]),
        "name": f"Mibera #{row['ID']}",  # Default name
        # Traits
        "background": get_val("background"),
        "body": get_val("body"),
        "shirt": get_val("shirt"),
        "face_accessory": get_val("face accessory"),
        "eyes": get_val("eyes"),
        "hair": get_val("hair"),
        "mouth": get_val("mouth"),
        "eyebrows": get_val("eyebrows"),
        "tattoo": get_val("tattoo"),
        "earrings": get_val("earrings"),
        "glasses": get_val("glasses"),
        "hat": get_val("hat"),
        "mask": get_val("mask"),
        "item": get_val("item"),
        "drug": get_val("drug"),
        "swag_rank": get_val("swag rank"),
        "swag_score": int(get_val("swag score")) if get_val("swag score") else None,
        "archetype": get_val("archetype"),
        "ancestor": get_val("ancestor"),
        "time_period": get_val("time period"),
        "birthday": get_val("birthday"),
        "birth_coordinates": get_val("birth coordinates"),
        "sun_sign": get_val("sun sign"),
        "moon_sign": get_val("moon sign"),
        "ascending_sign": get_val("ascending sign"),
        "element": get_val("element")
    }
    return params

def import_csv():
    if not os.path.exists(CSV_PATH):
        print(f"Error: {CSV_PATH} not found.")
        return

    conn = get_db_connection()
    cursor = conn.cursor()

    print(f"Reading {CSV_PATH}...")
    
    with open(CSV_PATH, 'r', encoding='utf-8-sig') as f: # utf-8-sig to handle BOM if present
        reader = csv.DictReader(f)
        
        count = 0
        for row in reader:
            params = map_csv_row_to_db_params(row)
            if not params:
                continue
            
            # Construct INSERT statement
            # We use named placeholders :key for clarity
            keys = params.keys()
            columns = ", ".join(keys)
            placeholders = ", ".join([f":{k}" for k in keys])
            
            sql = f"""
            INSERT INTO nfts ({columns}) 
            VALUES ({placeholders})
            ON CONFLICT(id) DO UPDATE SET
                background=excluded.background,
                body=excluded.body,
                shirt=excluded.shirt,
                face_accessory=excluded.face_accessory,
                eyes=excluded.eyes,
                hair=excluded.hair,
                mouth=excluded.mouth,
                eyebrows=excluded.eyebrows,
                tattoo=excluded.tattoo,
                earrings=excluded.earrings,
                glasses=excluded.glasses,
                hat=excluded.hat,
                mask=excluded.mask,
                item=excluded.item,
                drug=excluded.drug,
                swag_rank=excluded.swag_rank,
                swag_score=excluded.swag_score,
                archetype=excluded.archetype,
                ancestor=excluded.ancestor,
                time_period=excluded.time_period,
                birthday=excluded.birthday,
                birth_coordinates=excluded.birth_coordinates,
                sun_sign=excluded.sun_sign,
                moon_sign=excluded.moon_sign,
                ascending_sign=excluded.ascending_sign,
                element=excluded.element,
                updated_at=CURRENT_TIMESTAMP
            """
            
            try:
                cursor.execute(sql, params)
                count += 1
            except Exception as e:
                print(f"Error inserting ID {params['id']}: {e}")

            if count % 1000 == 0:
                print(f"Imported {count} rows...")
                conn.commit()

        conn.commit()
        print(f"✅ Successfully imported {count} items into the database.")
        conn.close()

if __name__ == "__main__":
    import_csv()
