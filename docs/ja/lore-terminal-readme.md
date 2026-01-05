# Mibera Lore Terminal (Phase 1)

Mibera NFTの隠された物語とパターンを分析するためのPythonツールセットです。

## セットアップ

1. 依存ライブラリのインストール:
```bash
pip install -r requirements.txt
```

2. データベースの初期化:
```bash
python setup_db.py
```
これにより `data/mibera.db` が作成されます。

## データ取得

IPFSからメタデータを取得し、データベースに保存します。

```bash
# 全件取得 (デフォルト: 1-10000)
python fetch_ipfs.py

# 範囲指定する場合（テスト用など）
START_ID=1 END_ID=100 python fetch_ipfs.py
```

※ 10,000件の取得には時間がかかります（数時間程度）。途中で中断しても、再度実行すれば未取得分から再開または更新されます。

## 分析実行

Traitの分布統計と1/1の検出を行います。

```bash
python analyze_traits.py > report.md
```
結果はMarkdown形式で出力されます。`report.md` を開いて確認してください。

## ファイル構成

- `setup_db.py`: SQLiteデータベースのスキーマ定義と作成
- `fetch_ipfs.py`: IPFSからメタデータを取得するスクリプト（リトライ機能付き）
- `analyze_traits.py`: 統計分析と1/1検出を行うスクリプト
- `data/`: データベースファイル保存場所
