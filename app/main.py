import os
import socket
from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()

fill_mask = pipeline(
    task="fill-mask",
    model="bert-base-uncased"
)

MASK_TOKEN = fill_mask.tokenizer.mask_token  # "[MASK]"

class MaskRequest(BaseModel):
    text: str

@app.get("/whoami")
def whoami():
    return {
        "hostname": socket.gethostname(),
        "pod_ip": os.getenv("POD_IP", "unknown")
    }


@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.get("/")
def health():
    return {"status": "ok", "mask_token": MASK_TOKEN}

@app.post("/fill-mask")
def predict(req: MaskRequest):
    if "<mask>" not in req.text and MASK_TOKEN not in req.text:
        return {
            "error": f"Input must contain <mask> or {MASK_TOKEN}"
        }

    text = req.text.replace("<mask>", MASK_TOKEN)
    return fill_mask(text)
