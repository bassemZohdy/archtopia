from fastapi import FastAPI

app = FastAPI(title="Intake")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
