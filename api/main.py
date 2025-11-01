from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
from gensim.models import KeyedVectors
import os
from pathlib import Path

app = FastAPI()

# モデルファイルのパス
MODEL_PATH = os.getenv("MODEL_PATH", "./wiki_nouns_only.model")

# モデルはグローバルで一度だけロード
# 起動時にモデルが存在しない場合のチェック
if not Path(MODEL_PATH).exists():
    raise FileNotFoundError(
        f"モデルファイルが見つかりません: {MODEL_PATH}\n"
        "download_model.pyを実行してモデルをダウンロードしてください。"
    )

model = KeyedVectors.load_word2vec_format(MODEL_PATH, binary=True)

class AnalyzeRequest(BaseModel):
    positive: list[str] = []
    negative: list[str] = []

class SimilarityRequest(BaseModel):
    word1: str
    word2: str

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/analyze")
async def analyze(req: AnalyzeRequest):
    """
    単語ベクトルの加算・減算による類似語検索
    例: positive=["王様", "女性"], negative=["男性"] → "女王"
    """
    try:
        if not req.positive and not req.negative:
            raise HTTPException(
                status_code=400,
                detail="positiveまたはnegativeのいずれかを指定してください"
            )
        
        result = model.most_similar(
            positive=req.positive, negative=req.negative, topn=1
        )
        return {"result": result}
    except KeyError as e:
        raise HTTPException(
            status_code=404,
            detail=f"単語がモデルに存在しません: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"分析中にエラーが発生しました: {str(e)}"
        )

@app.post("/similarity")
async def similarity(req: SimilarityRequest):
    """
    2つの単語間の類似度を計算（-1 〜 1の範囲）
    1に近いほど類似、-1に近いほど非類似
    """
    try:
        if not req.word1 or not req.word2:
            raise HTTPException(
                status_code=400,
                detail="word1とword2の両方を指定してください"
            )
        
        result = model.similarity(req.word1, req.word2)
        return {"result": float(result)}
    except KeyError as e:
        raise HTTPException(
            status_code=404,
            detail=f"単語がモデルに存在しません: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"類似度計算中にエラーが発生しました: {str(e)}"
        )
