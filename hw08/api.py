import os, secrets
from typing import Annotated
import numpy as np
import onnxruntime as ort
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
session = ort.InferenceSession(
    os.getenv("MODEL_PATH", "hw07/digits.onnx"), providers=["CPUExecutionProvider"]
)


class Sample(BaseModel):
    pixels: list[Annotated[float, Field(ge=0, le=1)]] = Field(
        min_length=64, max_length=64
    )


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(sample: Sample, x_api_key: str = Header(default="")):
    key = os.getenv("API_KEY")
    if key and not secrets.compare_digest(key, x_api_key):
        raise HTTPException(401, "Invalid key")
    logits = session.run(None, {"pixels": np.array([sample.pixels], dtype=np.float32)})[
        0
    ]
    return {"digit": int(logits.argmax(1)[0])}
