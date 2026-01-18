from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": " simple API-2 running"}
