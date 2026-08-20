from fastapi import FastAPI

app = FastAPI(title="JobTrack API")


@app.get("/")
def root():
    return {"message": "JobTrack API is running"}