import google.generativeai as genai
import os
from dotenv import load_dotenv
import glob
import time
from datetime import datetime
import json
import sqlite3

# Load API Key
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    # Try reading from .gemini/GEMINI_API_KEY if env var not set (fallback)
    try:
        with open("/Users/suzuki/.gemini/GEMINI_API_KEY", "r") as f:
            api_key = f.read().strip()
    except:
        pass

if not api_key:
    print("❌ ERROR: GEMINI_API_KEY not found in environment variables or config file.")
    exit(1)

genai.configure(api_key=api_key)

IMAGE_DIR = "images/parcels"
DB_PATH = "data/mibera.db"

# Generation config
generation_config = {
  "temperature": 1,
  "top_p": 0.95,
  "top_k": 40,
  "max_output_tokens": 8192,
  "response_mime_type": "application/json",
}

model = genai.GenerativeModel(
  model_name="gemini-2.0-flash", 
  generation_config=generation_config,
  system_instruction="""
  あなたはMibera NFTの隠された物語を分析する専門家です。
  提供された画像は、NFTのリビール前の「小包(Parcel)」の状態です。
  この小包には、宛名、切手、シール、消印、手書きのメモなどが貼られており、キャラクターの背景を示唆しています。
  
  画像を分析し、以下の情報をJSON形式で抽出してください：
  
  1.  **stamps**: 切手の特徴（国、絵柄、色、文字など）。複数ある場合はリストで。
  2.  **stickers**: シールの特徴（文字、ブランド、形、色）。例："Fragile", "Priority", "Air Mail"など。
  3.  **text**: 読み取れるテキスト（手書き、タイプ問わず）。特に宛名やメッセージ。
  4.  **colors**: 小包自体の色や、全体的な配色の印象（例：茶色の封筒、青い装飾など）。
  5.  **vibe**: 全体的な雰囲気から連想されるキーワード（例：不気味、レトロ、公的文書、ラブレター、密輸品など）。
  6.  **suspicious_items**: 何か普通でないもの、隠されたヒントのように見えるものがあれば。
  
  出力は必ず有効なJSONのみを返してください。
  """
)

def analyze_image(image_path):
    print(f"Analyzing {image_path}...")
    try:
        # Load image
        sample_file = genai.upload_file(path=image_path, display_name=os.path.basename(image_path))
        
        # Wait for file to become active
        while sample_file.state.name == "PROCESSING":
            time.sleep(1)
            sample_file = genai.get_file(sample_file.name)

        if sample_file.state.name == "FAILED":
            print(f"❌ Failed to process file {image_path}")
            return None

        response = model.generate_content([sample_file, "Describe this parcel in JSON structure defined in system instructions."])
        
        # Clean up
        genai.delete_file(sample_file.name)
        
        return response.text
    except Exception as e:
        print(f"❌ Error analyzing: {e}")
        return None

def save_analysis(nft_id, analysis_json):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create analysis column/table if not exists (simplifying to a separate table for now to be clean)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS parcel_analysis (
        nft_id INTEGER PRIMARY KEY,
        analysis_json TEXT,
        analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)
    
    cursor.execute("INSERT OR REPLACE INTO parcel_analysis (nft_id, analysis_json) VALUES (?, ?)", 
                   (nft_id, analysis_json))
    
    conn.commit()
    conn.close()
    print(f"✅ Saved analysis for #{nft_id}")

def main():
    # Get list of images
    images = glob.glob(os.path.join(IMAGE_DIR, "*.png"))
    
    if not images:
        print(f"No images found in {IMAGE_DIR}")
        return

    # Analyze a few samples
    print(f"Found {len(images)} images. Analyzing sample of 3...")
    
    # Sort by ID to be deterministic
    images.sort(key=lambda x: int(os.path.basename(x).split('.')[0]))
    
    for img_path in images[:3]:
        nft_id = int(os.path.basename(img_path).split('.')[0])
        result = analyze_image(img_path)
        
        if result:
            print(f"\n--- Result for #{nft_id} ---")
            print(result)
            save_analysis(nft_id, result)
            
            # Be nice to API limits
            time.sleep(2)

if __name__ == "__main__":
    main()
