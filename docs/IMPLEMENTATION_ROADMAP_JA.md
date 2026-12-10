# Implementation Roadmap - Mibera NFT Management System

## 日本語版 実装ロードマップ

このドキュメントでは、プロジェクトの改善のための6段階の実装計画を詳細に説明します。

---

## フェーズ1: ドキュメント整備（最優先）

### 目的
プロジェクトのセットアップ、使用方法、アーキテクチャを完全に文書化し、新規開発者やユーザーがスムーズにプロジェクトを理解・利用できるようにする。

### 成果物

#### 1. **README.md**（メインプロジェクトルート）
**内容**:
- プロジェクト概要（何をするシステムか）
- 主要機能の説明
- クイックスタートガイド
- 基本的な使用方法
- GitHub Actionsの手動実行方法
- ディレクトリ構成
- ライセンス情報

**見積もり時間**: 2時間

#### 2. **SETUP.md**（セットアップ詳細）
**内容**:
- Python環境のセットアップ（バージョン、仮想環境）
- Google Sheets API の設定方法
  - GCP プロジェクト作成
  - サービスアカウント作成
  - JSON キーのダウンロード
  - Sheets API 有効化
  - シート共有設定
- Magic Eden API トークン取得方法
- 環境変数の設定方法
- GitHub Secrets の設定方法
- ローカル実行とデバッグ手順

**見積もり時間**: 2時間

#### 3. **.env.example**（環境変数テンプレート）
**内容**:
```bash
# Google Sheets Configuration
GOOGLE_SERVICE_ACCOUNT_JSON={"type":"service_account",...}
SHEET_ID=your_google_sheet_id_here

# Magic Eden API
ME_BEARER_TOKEN=your_magic_eden_token_here

# IPFS Configuration
IPFS_CID=your_ipfs_cid_here

# Batch Processing
START_ID=1
BATCH_SIZE=100
TAB_NAME=MiberaDatas
```

**見積もり時間**: 30分

#### 4. **ARCHITECTURE.md**（システム設計ドキュメント）
**内容**:
- システムアーキテクチャ図
- データフロー図（IPFS → スクリプト → Google Sheets）
- Magic Eden API 統合フロー
- エラーハンドリング戦略
- バッチ処理ロジック
- GitHub Actions ワークフロー説明

**見積もり時間**: 2時間

#### 5. **API_DOCS.md**（API利用ガイド）
**内容**:
- Magic Eden API エンドポイント一覧
- レート制限とベストプラクティス
- IPFS Gateway の選択と設定
- Google Sheets API の制限とクォータ管理
- エラーコード一覧と対処法

**見積もり時間**: 1.5時間

### 完了条件
- ✅ 新規ユーザーがドキュメントだけで環境構築できる
- ✅ すべての環境変数が説明されている
- ✅ トラブルシューティングセクションが充実している

### 合計見積もり時間: **8時間**

---

## フェーズ2: コード品質改善

### 目的
コードの可読性、保守性、安全性を向上させる。

### タスク

#### 1. **型ヒント（Type Hints）の追加**

**対象ファイル**:
- `contract_create.py`
- `magiceden_update.py`
- その他すべてのPythonスクリプト

**変更例**:
```python
# Before
def column_letter(n):
    result = ""
    # ...
    
# After
def column_letter(n: int) -> str:
    result = ""
    # ...
```

**見積もり時間**: 2時間

#### 2. **ログ言語の統一（英語）**

**現在の問題**: フランス語と英語が混在
```python
# Before
print("✅ Ajouts : {count_added}, Mises à jour : {count_updated}")

# After  
print(f"✅ Added: {count_added}, Updated: {count_updated}")
```

**見積もり時間**: 1時間

#### 3. **設定値の外部化**

**ハードコードされた値を環境変数へ移行**:
- `SHEET_ID` → 環境変数
- `CONTRACT` → 環境変数
- `CHAIN` → 環境変数

**見積もり時間**: 1時間

#### 4. **エラーハンドリングの強化**

**改善箇所**:
- すべての例外に具体的な型を指定
- リトライロジックの改善（exponential backoff）
- エラー時のロールバック処理

**見積もり時間**: 3時間

#### 5. **Docstrings の追加**

**すべての関数とクラスに説明を追加**:
```python
def column_letter(n: int) -> str:
    """
    Convert a column number to Excel-style letter notation.
    
    Args:
        n: Column number (1-indexed)
        
    Returns:
        Column letter (e.g., 1 -> 'A', 27 -> 'AA')
        
    Example:
        >>> column_letter(1)
        'A'
        >>> column_letter(27)
        'AA'
    """
    # ...
```

**見積もり時間**: 2時間

### 完了条件
- ✅ すべての関数に型ヒントとdocstringがある
- ✅ すべてのログが英語
- ✅ 設定値がハードコードされていない
- ✅ 例外処理が網羅的

### 合計見積もり時間: **9時間**

---

## フェーズ3: テストインフラ構築

### 目的
自動テストによりコード品質を保証し、リグレッションを防ぐ。

### タスク

#### 1. **pytest セットアップ**

**ファイル作成**:
```
tests/
├── __init__.py
├── conftest.py              # pytest設定
├── test_contract_create.py
├── test_magiceden_update.py
└── fixtures/                # テストデータ
    ├── mock_ipfs_response.json
    └── mock_me_response.json
```

**見積もり時間**: 2時間

#### 2. **ユニットテスト作成**

**対象**:
- `column_letter()` 関数
- 画像処理ロジック
- データ抽出ロジック
- エラーハンドリング

**例**:
```python
def test_column_letter():
    assert column_letter(1) == "A"
    assert column_letter(26) == "Z"
    assert column_letter(27) == "AA"
```

**見積もり時間**: 4時間

#### 3. **統合テスト（モック使用）**

**テスト対象**:
- IPFS API 呼び出し（モック）
- Magic Eden API 呼び出し（モック）
- Google Sheets 書き込み（モック）

**ライブラリ**: `pytest-mock`, `requests-mock`

**見積もり時間**: 4時間

#### 4. **GitHub Actions でテスト自動化**

**ワークフローファイル**: `.github/workflows/test.yml`

```yaml
name: Run Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: pytest --cov=. --cov-report=xml
      - uses: codecov/codecov-action@v3
```

**見積もり時間**: 2時間

### 完了条件
- ✅ テストカバレッジ >80%
- ✅ すべてのPRでテストが自動実行される
- ✅ テスト失敗時は自動的にマージブロック

### 合計見積もり時間: **12時間**

---

## フェーズ4: 設定管理システム

### 目的
複数のNFTコレクションや環境に柔軟に対応可能な設定システムを構築。

### タスク

#### 1. **設定ファイル作成 (`config.yaml`)**

```yaml
# config.yaml
collections:
  mibera:
    contract: "0x6666397dfe9a8c469bf65dc744cb1c733416c420"
    chain: "berachain"
    ipfs_cid: "bafybeib3qubk5sxdskvzfiamq4dbmqchooqvhpjox7tx3bgfqvg7aalmdm"
    sheet_id: "1UkMKK16gEpm8mZykmLU8qY-9qYf3tc4xbDlhSe2YUtc"
    tabs:
      main: "MiberaDatas"
      stats: "MagicEden"
    max_supply: 10000
    
  miladies:
    contract: "0x..."
    chain: "ethereum"
    # ...

magic_eden:
  base_url: "https://api-mainnet.magiceden.dev"
  rate_limit_qps: 2
  
google_sheets:
  scope:
    - "https://spreadsheets.google.com/feeds"
    - "https://www.googleapis.com/auth/drive"
    
processing:
  default_batch_size: 100
  retry_max_attempts: 3
  retry_backoff_factor: 2
  
image_optimization:
  resize_factor: 0.2
  jpeg_quality: 70
  max_base64_size: 50000
```

**見積もり時間**: 2時間

#### 2. **設定ローダー実装**

```python
# config_loader.py
import yaml
from typing import Dict, Any

def load_config(config_path: str = "config.yaml") -> Dict[str, Any]:
    """Load and validate configuration from YAML file."""
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    validate_config(config)
    return config
```

**見積もり時間**: 2時間

#### 3. **スクリプトをコレクション名で実行可能に**

```bash
# Before
START_ID=1 BATCH_SIZE=100 python contract_create.py

# After
python contract_create.py --collection mibera --start-id 1 --batch-size 100
```

**見積もり時間**: 3時間

#### 4. **設定バリデーション**

```python
def validate_config(config: Dict[str, Any]) -> None:
    """Validate configuration structure and values."""
    required_keys = ["collections", "magic_eden", "google_sheets"]
    for key in required_keys:
        if key not in config:
            raise ValueError(f"Missing required config key: {key}")
    # ...
```

**見積もり時間**: 2時間

### 完了条件
- ✅ 環境変数に依存しない設定ファイル
- ✅ 複数コレクションを単一設定ファイルで管理
- ✅ 設定のスキーマバリデーション

### 合計見積もり時間: **9時間**

---

## フェーズ5: モニタリングと可観測性

### 目的
システムの健全性を監視し、エラー時に迅速に対応できる仕組みを構築。

### タスク

#### 1. **Discord / Slack 通知統合**

**GitHub Actions ワークフローに追加**:
```yaml
- name: Notify on failure
  if: failure()
  uses: appleboy/discord-action@master
  with:
    webhook_id: ${{ secrets.DISCORD_WEBHOOK_ID }}
    webhook_token: ${{ secrets.DISCORD_WEBHOOK_TOKEN }}
    message: "❌ Workflow failed: ${{ github.workflow }}"
```

**見積もり時間**: 2時間

#### 2. **実行メトリクスの記録**

**Google Sheets に実行ログを保存**:
```
ExecutionLog シート:
| Timestamp | Workflow | StartID | EndID | Duration | Status | ErrorCount |
```

**見積もり時間**: 3時間

#### 3. **ヘルスチェックエンドポイント**

**簡易APIサーバーを追加** (オプション):
```python
# health_check.py
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/health')
def health():
    # Check Google Sheets connection
    # Check Magic Eden API
    # Check IPFS gateway
    return jsonify({"status": "healthy"})
```

**見積もり時間**: 3時間

#### 4. **リトライロジックの改善**

**Exponential Backoff 実装**:
```python
import time
from typing import Callable, Any

def retry_with_backoff(
    func: Callable,
    max_retries: int = 3,
    backoff_factor: int = 2
) -> Any:
    """Execute function with exponential backoff retry."""
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            wait_time = backoff_factor ** attempt
            time.sleep(wait_time)
```

**見積もり時間**: 2時間

### 完了条件
- ✅ ワークフロー失敗時に通知が届く
- ✅ 実行履歴が可視化されている
- ✅ リトライロジックが堅牢

### 合計見積もり時間: **10時間**

---

## フェーズ6: 高度な機能

### 目的
パフォーマンス向上と機能拡張。

### タスク

#### 1. **並列処理の実装**

**`concurrent.futures` を使用**:
```python
from concurrent.futures import ThreadPoolExecutor

def process_batch_parallel(ids: List[int], max_workers: int = 10):
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(process_single_nft, ids))
    return results
```

**見積もり時間**: 4時間

#### 2. **キャッシング層の追加**

**Redisまたはローカルファイルキャッシュ**:
```python
import json
from pathlib import Path

def get_cached_metadata(nft_id: int) -> Optional[Dict]:
    cache_file = Path(f".cache/{nft_id}.json")
    if cache_file.exists():
        return json.loads(cache_file.read_text())
    return None
```

**見積もり時間**: 3時間

#### 3. **Webhook サポート**

**リアルタイム更新通知**:
```python
def send_webhook(url: str, data: Dict):
    requests.post(url, json=data)
```

**見積もり時間**: 2時間

#### 4. **マルチチェーン対応**

**Ethereum, Polygon, Base などをサポート**:
- 各チェーンのエンドポイント設定
- チェーン固有のロジック分離

**見積もり時間**: 5時間

#### 5. **データエクスポート機能**

**CSV, JSON, SQLへのエクスポート**:
```python
def export_to_csv(data: List[Dict], output_path: str):
    import csv
    # ...
```

**見積もり時間**: 3時間

### 完了条件
- ✅ 処理速度が3倍以上向上
- ✅ キャッシュヒット率 >70%
- ✅ 複数チェーンに対応

### 合計見積もり時間: **17時間**

---

## 総見積もり時間

| フェーズ | 説明 | 見積もり時間 |
|---------|------|-------------|
| Phase 1 | ドキュメント整備 | 8時間 |
| Phase 2 | コード品質改善 | 9時間 |
| Phase 3 | テストインフラ | 12時間 |
| Phase 4 | 設定管理 | 9時間 |
| Phase 5 | モニタリング | 10時間 |
| Phase 6 | 高度な機能 | 17時間 |
| **合計** | | **65時間** |

---

## 推奨実装順序

### 短期（1-2週間）
1. **Phase 1: ドキュメント** （最優先）
2. **Phase 2: コード品質** （並行可能）

### 中期（3-4週間）
3. **Phase 3: テスト** （品質保証）
4. **Phase 5: モニタリング** （運用改善）

### 長期（5-8週間）
5. **Phase 4: 設定管理** （拡張性）
6. **Phase 6: 高度な機能** （オプショナル）

---

## リスク管理

### 高リスク項目
- Magic Eden API の仕様変更 → バージョニングと変更検知
- Google Sheets クォータ制限 → バッチ最適化とキャッシング
- IPFS ゲートウェイダウン → フォールバックゲートウェイ

### リスク軽減策
- すべてのAPIをバージョン管理
- 複数のフォールバックオプションを用意
- 定期的なモニタリングとアラート
