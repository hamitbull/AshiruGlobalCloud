from fastapi import FastAPI
from trainer import train_model

app = FastAPI()

@app.post("/train")
def train(task: str):
    return train_model(task)
