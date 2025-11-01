"""
モデルをダウンロードするスクリプト
デプロイ時に一度だけ実行される
"""
import os
import urllib.request
from pathlib import Path

MODEL_URL = os.getenv("MODEL_URL", "")  # 環境変数で設定
MODEL_PATH = "./wiki_nouns_only.model"

def download_model():
    """モデルファイルが存在しない場合のみダウンロード"""
    if Path(MODEL_PATH).exists():
        print(f"モデルは既に存在します: {MODEL_PATH}")
        return
    
    if not MODEL_URL:
        print("警告: MODEL_URL環境変数が設定されていません")
        return
    
    print(f"モデルをダウンロード中: {MODEL_URL}")
    try:
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
        print(f"モデルのダウンロード完了: {MODEL_PATH}")
    except Exception as e:
        print(f"エラー: モデルのダウンロードに失敗しました: {e}")
        raise

if __name__ == "__main__":
    download_model()

