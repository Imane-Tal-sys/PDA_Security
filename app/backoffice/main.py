from fastapi import FastAPI
import uvicorn

app = FastAPI(title="PDA Security Back-Office", version="1.0")

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)