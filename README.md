# Word Sense API

Word2Vecモデルを使用した単語の類似度分析APIです。

## 🚀 Railwayでのデプロイ

### 1. モデルファイルの準備

140MBのモデルファイルをGitリポジトリに含めるのは推奨されないため、外部ストレージを使用します。

#### オプションA: GitHub Releases（推奨）

```bash
# GitHubでリリースを作成してモデルファイルをアップロード
gh release create v1.0.0 wiki_nouns_only.model --title "Initial Model" --notes "Word2Vec model"

# ダウンロードURLを取得（例）
# https://github.com/USERNAME/REPO/releases/download/v1.0.0/wiki_nouns_only.model
```

#### オプションB: Google Drive

1. [Google Drive](https://drive.google.com/)にモデルファイルをアップロード
2. 右クリック→「共有」→「リンクを知っている全員」に設定
3. ファイルIDをコピー（URLの `/d/` と `/view` の間）
4. ダイレクトリンクを作成：
   ```
   https://drive.google.com/uc?export=download&id=<FILE_ID>
   ```

#### オプションC: Dropbox

1. Dropboxにアップロード
2. 共有リンクを作成
3. URLの最後の `?dl=0` を `?dl=1` に変更

### 2. GitHubリポジトリにプッシュ

```bash
git init
git add .
git commit -m "feat: initial commit"
git remote add origin https://github.com/USERNAME/REPO.git
git push -u origin main
```

### 3. Railwayでデプロイ

1. [Railway](https://railway.app/)にサインアップ（GitHubアカウントで可能）
2. 「New Project」をクリック
3. 「Deploy from GitHub repo」を選択
4. リポジトリを接続
5. **環境変数を設定**：
   - プロジェクト画面で「Variables」タブを開く
   - 以下を追加：
     ```
     MODEL_URL=<モデルファイルのダイレクトダウンロードURL>
     ```
6. 自動的にビルドとデプロイが開始されます
7. デプロイ完了後、「Settings」→「Networking」→「Generate Domain」でURLを取得

### Railwayの特徴

- ✅ **月500時間の無料枠**（約20日間常時稼働可能）
- ✅ **512MB RAM**（モデルの読み込みに十分）
- ✅ **自動デプロイ**（Gitプッシュで自動更新）
- ✅ **スリープなし**（常時稼働）
- ⚠️ クレジットカード登録が必要（無料枠内なら課金なし）

### 初回デプロイ時の注意

- モデルのダウンロードに数分かかります
- ビルドログで進行状況を確認できます
- メモリ不足エラーが出た場合は、Settings → Resources で512MBを確保してください

## 📦 ローカル開発

### セットアップ

```bash
# 仮想環境を作成
python -m venv venv

# 仮想環境を有効化
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# 依存関係をインストール
pip install -r requirements.txt

# 環境変数を設定（.env.example を参考に）
# または、モデルファイルを手動でルートディレクトリに配置
```

### 起動

```bash
# 開発サーバーを起動
uvicorn api.main:app --reload

# ブラウザで http://localhost:8000 にアクセス
# API仕様は http://localhost:8000/docs で確認可能（Swagger UI）
```

## 🔧 API エンドポイント

### ルート（ヘルスチェック）
```bash
GET /
```

**レスポンス：**
```json
{
  "message": "Hello World"
}
```

### 単語分析
```bash
POST /analyze
```

**リクエスト：**
```json
{
  "positive": ["王様", "女性"],
  "negative": ["男性"]
}
```

**レスポンス：**
```json
{
  "result": [["女王", 0.8234]]
}
```

**説明：**
単語ベクトルの加算・減算による類似語検索。例えば「王様 - 男性 + 女性」に最も近い単語を見つけます。

### 類似度計算
```bash
POST /similarity
```

**リクエスト：**
```json
{
  "word1": "犬",
  "word2": "猫"
}
```

**レスポンス：**
```json
{
  "result": 0.7854
}
```

**説明：**
2つの単語間の類似度を計算（-1 〜 1の範囲）。1に近いほど類似、-1に近いほど非類似。

## 🧪 動作確認

### cURLでテスト

```bash
# ヘルスチェック
curl https://your-app.railway.app/

# 類似度計算
curl -X POST https://your-app.railway.app/similarity \
  -H "Content-Type: application/json" \
  -d '{"word1":"犬","word2":"猫"}'

# 単語分析
curl -X POST https://your-app.railway.app/analyze \
  -H "Content-Type: application/json" \
  -d '{"positive":["王様","女性"],"negative":["男性"]}'
```

### PowerShellでテスト（Windows）

```powershell
# ヘルスチェック
Invoke-RestMethod -Uri "https://your-app.railway.app/" -Method Get

# 類似度計算
$body = @{
    word1 = "犬"
    word2 = "猫"
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://your-app.railway.app/similarity" `
  -Method Post `
  -ContentType "application/json" `
  -Body $body

# 単語分析
$body = @{
    positive = @("王様", "女性")
    negative = @("男性")
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://your-app.railway.app/analyze" `
  -Method Post `
  -ContentType "application/json" `
  -Body $body
```

## 📝 プロジェクト構成

```
API/
├── api/
│   ├── __init__.py
│   └── main.py              # FastAPIアプリケーション
├── .gitignore
├── download_model.py        # モデルダウンロードスクリプト
├── railway.json             # Railway設定ファイル
├── requirements.txt         # Python依存関係
└── README.md
```

## 📋 環境変数

| 変数名 | 説明 | 必須 |
|--------|------|------|
| `MODEL_URL` | モデルファイルのダウンロードURL | ✅ |
| `MODEL_PATH` | モデルファイルのローカルパス | ❌（デフォルト: `./wiki_nouns_only.model`） |
| `PORT` | サーバーのポート番号 | ❌（Railwayが自動設定） |

## ⚠️ トラブルシューティング

### エラー: "Model file not found"

**原因：** モデルのダウンロードに失敗

**解決方法：**
1. Railway の Variables タブで `MODEL_URL` が正しく設定されているか確認
2. URLがダイレクトダウンロードリンクになっているか確認
3. デプロイログを確認してエラーメッセージを確認

### エラー: "Out of memory"

**原因：** RAMが不足

**解決方法：**
1. Railway の Settings → Resources で512MB RAMを確保
2. 無料プランの制限を超える場合は、モデルの最適化を検討

### デプロイが遅い

**原因：** モデルのダウンロードに時間がかかる

**対処：**
- 初回デプロイ時は5〜10分程度かかる場合があります
- GitHub Releasesを使用すると比較的高速です
- ダウンロードの進行状況はデプロイログで確認できます

## 🔒 セキュリティ

- APIキーや機密情報は環境変数で管理してください
- 本番環境では適切なレート制限を設定することを推奨します
- CORSの設定が必要な場合は `api/main.py` に追加してください

## 📚 技術スタック

- **FastAPI** - 高速なPython Webフレームワーク
- **Gensim** - Word2Vecモデルの読み込みと操作
- **Uvicorn** - ASGIサーバー
- **Railway** - デプロイプラットフォーム

## 📄 ライセンス

このプロジェクトのライセンスについては、適切なライセンスファイルを追加してください。
