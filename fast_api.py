from fastapi import FastAPI
import pickle
import pandas as pd
import uvicorn
import os

app = FastAPI()

# Load model from correct path
MODEL_PATH = 'model.pkl'
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"{MODEL_PATH} not found")

with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

@app.post("/predict")
async def predict(data: dict):
    df = pd.DataFrame([data])
    prediction = model.predict(df)
    return {"prediction": float(prediction[0])}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
