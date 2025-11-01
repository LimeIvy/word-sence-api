# 🚂 Railway デプロイ手順（ステップバイステップ）

このガイドでは、Word Sense APIをRailwayに最短でデプロイする手順を説明します。

## ⏱️ 所要時間

- 初回セットアップ：約10〜15分
- 以降のデプロイ：約3〜5分（自動）

---

## 📋 事前準備チェックリスト

- [ ] GitHubアカウント
- [ ] モデルファイル（`wiki_nouns_only.model`、140MB）
- [ ] クレジットカード（Railwayの登録に必要、無料枠内なら課金なし）

---

## ステップ1️⃣ : モデルファイルを外部にアップロード

### オプションA: GitHub Releases（最も簡単・推奨）

```bash
# 1. GitHubリポジトリを作成
# https://github.com/new でリポジトリを作成（例: word-sense-api）

# 2. ローカルでGitの初期化
cd C:\Developments\word-sence\API
git init
git add .
git commit -m "feat: initial commit"

# 3. リモートリポジトリを追加
git remote add origin https://github.com/USERNAME/word-sense-api.git
git push -u origin main

# 4. GitHub CLIでリリースを作成（またはWeb UIで作成）
gh release create v1.0.0 wiki_nouns_only.model --title "Model v1.0" --notes "Word2Vec model"

# 5. ダウンロードURLをメモ
# 形式: https://github.com/USERNAME/word-sense-api/releases/download/v1.0.0/wiki_nouns_only.model
```

**GitHub CLIがない場合（Web UIで作成）：**

1. GitHubリポジトリページで「Releases」をクリック
2. 「Create a new release」をクリック
3. Tag version: `v1.0.0`
4. Release title: `Model v1.0`
5. 「Attach binaries」でモデルファイルをアップロード
6. 「Publish release」をクリック
7. アップロードされたファイルを右クリック→「リンクのアドレスをコピー」

### オプションB: Google Drive

1. https://drive.google.com/ にアクセス
2. モデルファイルをアップロード
3. ファイルを右クリック→「共有」
4. 「リンクを知っている全員」に変更→「リンクをコピー」
5. URLから**ファイルID**を抽出（`/d/`と`/view`の間）
6. ダイレクトリンクを作成：
   ```
   https://drive.google.com/uc?export=download&id=<FILE_ID>
   ```

---

## ステップ2️⃣ : Railwayにデプロイ

### 1. Railwayにサインアップ

1. https://railway.app/ にアクセス
2. 「Login」をクリック
3. 「Login with GitHub」でログイン
4. 権限を承認

### 2. プロジェクトを作成

1. ダッシュボードで「New Project」をクリック
2. 「Deploy from GitHub repo」を選択
3. 「Configure GitHub App」をクリック
4. アクセス権を付与するリポジトリを選択
   - 「Only select repositories」→ `word-sense-api` を選択
   - 「Save」をクリック
5. リポジトリ一覧から `word-sense-api` を選択

### 3. 環境変数を設定

1. デプロイが自動開始されますが、一旦失敗します（MODEL_URLがないため）
2. プロジェクト画面で「Variables」タブをクリック
3. 「New Variable」をクリック
4. 以下を追加：
   ```
   Variable Name: MODEL_URL
   Value: https://github.com/USERNAME/word-sense-api/releases/download/v1.0.0/wiki_nouns_only.model
   ```
5. 「Add」をクリック

### 4. 再デプロイ

1. 「Deployments」タブをクリック
2. 最新のデプロイメントの右側にある「⋮」→「Redeploy」をクリック
3. ビルドログを確認：
   ```
   ✓ Downloading model...
   ✓ Installing dependencies...
   ✓ Starting server...
   ```
4. デプロイ完了まで5〜10分待機

### 5. URLを取得

1. プロジェクト画面で「Settings」タブをクリック
2. 「Networking」セクションを開く
3. 「Generate Domain」をクリック
4. URLが生成されます（例: `word-sense-api-production.up.railway.app`）

---

## ステップ3️⃣ : 動作確認

### ブラウザでアクセス

```
https://your-app.railway.app/
```

**期待される結果：**
```json
{"message":"Hello World"}
```

### APIドキュメントを確認

```
https://your-app.railway.app/docs
```

FastAPIの自動生成されたSwagger UIが表示されます。

### cURLでテスト

```bash
# 類似度計算
curl -X POST https://your-app.railway.app/similarity \
  -H "Content-Type: application/json" \
  -d "{\"word1\":\"犬\",\"word2\":\"猫\"}"

# 単語分析
curl -X POST https://your-app.railway.app/analyze \
  -H "Content-Type: application/json" \
  -d "{\"positive\":[\"王様\",\"女性\"],\"negative\":[\"男性\"]}"
```

### PowerShellでテスト（Windows）

```powershell
# 類似度計算
$body = @{
    word1 = "犬"
    word2 = "猫"
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://your-app.railway.app/similarity" `
  -Method Post `
  -ContentType "application/json" `
  -Body $body
```

---

## 🔄 コード更新時の自動デプロイ

Railwayは自動的にGitHubと連携しています。

```bash
# コードを修正
# api/main.py などを編集

# コミット＆プッシュ
git add .
git commit -m "feat: add new feature"
git push

# 自動的にRailwayでデプロイが開始されます
```

デプロイの進行状況は、Railwayのダッシュボードで確認できます。

---

## 📊 モニタリング

### デプロイログの確認

1. プロジェクト画面で「Deployments」タブ
2. デプロイメントをクリック
3. ログが表示されます

### リアルタイムログの確認

1. プロジェクト画面で「Deployments」タブ
2. 「View Logs」をクリック
3. アプリケーションのリアルタイムログが表示されます

### メトリクスの確認

1. プロジェクト画面で「Metrics」タブ
2. CPU、メモリ、ネットワークの使用状況を確認

### 無料枠の使用状況

1. 右上のアイコン→「Usage」をクリック
2. 月の使用時間を確認（無料枠: 500時間）

---

## ⚠️ トラブルシューティング

### ❌ ビルドエラー: "Model file not found"

**原因：** `MODEL_URL`が設定されていない、または間違っている

**解決：**
1. Variables タブで`MODEL_URL`を確認
2. URLをブラウザで開いてダウンロードできるか確認
3. GitHub Releasesの場合、ファイルが公開されているか確認

### ❌ ランタイムエラー: "Out of memory"

**原因：** RAMが不足

**解決：**
1. Settings → Resources で512MBを確保
2. それでも不足する場合は有料プラン（$5/月〜）へアップグレード

### ⚠️ デプロイは成功したが、レスポンスが遅い

**原因：** モデルの読み込みに時間がかかる

**対処：**
- 初回リクエストは遅くなることがあります（コールドスタート）
- 2回目以降は高速になります
- Railwayは常時稼働なので、スリープからの復帰はありません

### 📱 Railway CLIでのデバッグ

```bash
# Railway CLIをインストール
npm i -g @railway/cli

# ログイン
railway login

# プロジェクトにリンク
railway link

# ログを表示
railway logs

# 環境変数を確認
railway variables

# ローカルで環境変数を使用してテスト
railway run uvicorn api.main:app --reload
```

---

## 💰 コスト管理

### 無料枠の詳細

- **稼働時間：** 500時間/月（約20日間常時稼働）
- **RAM：** 512MB
- **CPU：** 共有vCPU
- **帯域幅：** 100GB/月
- **ビルド時間：** 無制限

### コスト削減のヒント

1. **開発環境と本番環境を分ける**
   - 開発環境は必要な時だけ稼働
   - Settings → Sleep で手動スリープ可能

2. **使用状況を定期的にチェック**
   - Usage ページで月の使用量を確認

3. **不要なサービスは削除**
   - 使わなくなったプロジェクトは削除

---

## 🎉 完了！

これでWord Sense APIがRailwayにデプロイされました。

### 次のステップ

- [ ] カスタムドメインを設定（オプション）
- [ ] モニタリング・アラートを設定
- [ ] API認証を追加（セキュリティ強化）
- [ ] レート制限を実装
- [ ] フロントエンドアプリを構築して連携

---

## 📚 参考リンク

- [Railway公式ドキュメント](https://docs.railway.app/)
- [FastAPI公式ドキュメント](https://fastapi.tiangolo.com/)
- [Gensimドキュメント](https://radimrehurek.com/gensim/)

