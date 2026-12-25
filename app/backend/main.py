from contextlib import asynccontextmanager
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, RedirectResponse
from schemas import TripSample

MODEL_PATH = Path(__file__).resolve().parents[2] / "model" / "battery_power_model.pkl"
ml = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    ml.update(joblib.load(MODEL_PATH))
    print("Model loaded successfully.")
    yield
    ml.clear()

app = FastAPI(title="Battery Power Prediction API", lifespan=lifespan)

@app.exception_handler(RequestValidationError)
async def invalid_input(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=500, 
        content={"errors": f"{type(exc).__name__}: {exc}"}
    )


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

@app.get("/health")
def health_check():
    return {"status": "ok", "model_loaded": "model" in ml}

@app.get("/info")
def info():
    return {
        "model": type(ml["model"]).__name__,
        "n_features": len(ml["features"]),
        "features": ml["features"],
    }

@app.get('/', include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

@app.post("/predict")
def predict(sample: TripSample):
    row = pd.DataFrame([sample.model_dump(by_alias=True)])[ml["features"]].astype(float)
    x = ml["imputer"].transform(row)
    tree_preds = np.array([tree.predict(x)[0] for tree in ml["model"].estimators_])
    return {
        "battery_power_kw": round(float(tree_preds.mean()), 3),
        "tree_spread_kw": round(float(tree_preds.std()), 3),
    }