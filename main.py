from fastapi import FastAPI
app = FastAPI()

@app.get("/Hello")
def welcome():
    return {"message": "Hello, welcome to mini-RAG!"}