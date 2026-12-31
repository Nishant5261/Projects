from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
import joblib
import pandas as pd
import time
import traceback

FEATURE_COLS = [
    "recency",
    "model_recency",
    "customer_tenure",
    "frequency",
    "monetary",
    "avg_order_value",
]

app = FastAPI(title="CLV API")

try:
    model = joblib.load("clv_model.pkl")
    if hasattr(model, "set_params"):
        model.set_params(n_jobs=1)
    print("✅ Model loaded successfully.")
except Exception as e:
    print(f"❌ Model load error: {e}")
    model = None

class Customer(BaseModel):
    recency: int = Field(..., ge=0)
    model_recency: int = Field(..., ge=0)
    customer_tenure: int = Field(..., ge=0)
    frequency: int = Field(..., ge=0)
    monetary: float = Field(..., ge=0.0)
    avg_order_value: float = Field(..., ge=0.0)

@app.get("/health")
def health():
    if model is None:
        return JSONResponse(status_code=503, content={"status": "unhealthy", "model_loaded": False})
    return {"status": "ok", "model_loaded": True}

@app.post("/predict_clv")
def predict(customer: Customer):
    if model is None:
        return JSONResponse(
            status_code=500,
            content={"detail": "Model failed to load on server startup. Check terminal logs."},
        )
    try:
        start_time = time.time()
        payload = customer.model_dump()
        input_df = pd.DataFrame([[payload[col] for col in FEATURE_COLS]], columns=FEATURE_COLS)
        pred = max(0.0, float(model.predict(input_df)[0]))
        return JSONResponse({
            "status": "success",
            "data": {"predicted_usd": round(pred, 2)},
            "metadata": {"processing_time_ms": round((time.time() - start_time) * 1000, 2)},
        })
    except Exception as e:
        error_trace = traceback.format_exc()
        print(error_trace)
        return JSONResponse(
            status_code=500,
            content={"detail": "Prediction execution failed.", "error_message": str(e)},
        )
