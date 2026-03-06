from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def read_root():
    return {"message": "FitPlan AI backend is running"}
