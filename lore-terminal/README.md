# Mibera Lore Terminal (Phase 1)

Python toolkit for analyzing hidden narratives and patterns within the Mibera NFT collection.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Initialize database:
```bash
python setup_db.py
```
This creates `data/mibera.db`.

## Data Fetching

Fetch metadata from IPFS and populate the database.

```bash
# Fetch all (default: 1-10000)
python fetch_ipfs.py

# Specify range (e.g., for testing)
START_ID=1 END_ID=100 python fetch_ipfs.py
```

**Note**: Fetching 10,000 NFTs may take several hours. You can restart safely—already-fetched data will be skipped or updated.

## Analysis

Generate trait distribution statistics and detect 1/1 patterns.

```bash
python analyze_traits.py > report.md
```
Results are output in Markdown format. Open `report.md` to review.

## File Structure

- `setup_db.py`: SQLite database schema definition and creation
- `fetch_ipfs.py`: Metadata fetcher from IPFS (with retry logic)
- `analyze_traits.py`: Statistical analysis and 1/1 detection
- `data/`: Database storage directory

