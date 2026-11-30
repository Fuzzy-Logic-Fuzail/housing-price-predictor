from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import joblib
import pandas as pd

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

model = joblib.load("model.pkl")   # put the pkl in the same folder as main.py

class AgeInput(BaseModel):
    age: float

@app.post("/predict")
def predict(data: AgeInput):
    X = pd.DataFrame({"age": [data.age]})   # column name must match training: "age"
    pred = model.predict(X)
    return {"prediction": float(pred[0])}