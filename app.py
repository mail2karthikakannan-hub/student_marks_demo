"""Student Marks Prediction API: ML model + SQLite history + a demo page.

Run:  python -m uvicorn app:app --reload
Page: http://127.0.0.1:8000/      Swagger UI: http://127.0.0.1:8000/docs
"""

import joblib
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from config import BASE_DIR, MODEL_PATH, PASS_MARK
from db import get_history, get_leaderboard, init_db, save_prediction

app = FastAPI(
    title="Student Marks Prediction API",
    description="Send study details as JSON, get the predicted marks. Every call is saved.",
    version="2.0.0",
)

model = joblib.load(MODEL_PATH)  # load the saved model ONCE, at start-up
init_db()                        # make sure the history table exists


# REQUEST: the features the client must send
class StudentInput(BaseModel):
    name: str = Field(default="Anonymous", max_length=20, description="Student name")
    hours_studied: float = Field(ge=0, le=24, description="Study hours per day")
    attendance_percentage: float = Field(ge=0, le=100, description="Attendance in %")
    previous_score: float = Field(ge=0, le=100, description="Previous exam score (0-100)")


# RESPONSE: what we send back
class PredictionOutput(BaseModel):
    predicted_marks: float = Field(description="Predicted final marks (0-100)")
    result: str = Field(description=f"Pass if marks >= {PASS_MARK}, otherwise Fail")


@app.get("/", include_in_schema=False)
def demo_page():
    """Serve the demo page."""
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/health", tags=["General"])
def health():
    """Tell monitoring tools the service is alive."""
    return {"status": "ok", "model_loaded": model is not None}


@app.post("/predict", response_model=PredictionOutput, tags=["Prediction"])
def predict(student: StudentInput):
    """Predict the final marks of one student and save the prediction."""
    # Step 1: features in the SAME order as training
    features = [[student.hours_studied, student.attendance_percentage, student.previous_score]]

    # Step 2: ask the model
    try:
        marks = model.predict(features)[0]
    except Exception:
        raise HTTPException(status_code=500, detail="Prediction failed")
    marks = round(max(0, min(100, float(marks))), 2)  # keep between 0 and 100
    result = "Pass" if marks >= PASS_MARK else "Fail"

    # Step 3: remember it in the database
    name = student.name.strip() or "Anonymous"
    save_prediction(
        name, student.hours_studied, student.attendance_percentage,
        student.previous_score, marks, result,
    )
    return {"predicted_marks": marks, "result": result}


@app.get("/history", tags=["Prediction"])
def history():
    """Return the latest saved predictions, newest first."""
    return get_history()


@app.get("/leaderboard", tags=["Prediction"])
def leaderboard():
    """Return the top predicted marks, best first."""
    return get_leaderboard()
