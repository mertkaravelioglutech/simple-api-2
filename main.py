from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API-2 running"}
