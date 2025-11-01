# Word Sense API

Word2Vecモデルを使用した単語の類似度分析APIです。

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

`MODEL_URL` | モデルファイルのダウンロードURL | ✅ |



## 📚 技術スタック

- **FastAPI** - 高速なPython Webフレームワーク
- **Gensim** - Word2Vecモデルの読み込みと操作
- **Uvicorn** - ASGIサーバー
- **Railway** - デプロイプラットフォーム
