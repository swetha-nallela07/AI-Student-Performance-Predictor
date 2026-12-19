
import pickle
from pathlib import Path

import pandas as pd


# =====================================
# MODEL CONFIGURATION
# =====================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "trained_model.pkl"

FEATURES = [
    "study_hours",
    "attendance",
    "previous_score",
    "assignment_completion"
]


# =====================================
# LOAD MODEL
# =====================================

def load_model():

    if not MODEL_PATH.exists():

        raise FileNotFoundError(
            "Trained model not found. "
            "Run train_model.py first."
        )

    with open(MODEL_PATH, "rb") as file:

        model = pickle.load(file)

    # Verify trained feature names
    model_features = getattr(
        model,
        "feature_names_in_",
        None
    )

    if model_features is not None:

        if list(model_features) != FEATURES:

            raise ValueError(
                "Model features do not match the current application. "
                "Please retrain the model."
            )

    return model


# =====================================
# VALIDATE INPUT
# =====================================

def validate_input(
    study_hours,
    attendance,
    previous_score,
    assignment_completion
):

    values = {
        "study_hours": study_hours,
        "attendance": attendance,
        "previous_score": previous_score,
        "assignment_completion": assignment_completion
    }

    limits = {
        "study_hours": (0, 24),
        "attendance": (0, 100),
        "previous_score": (0, 100),
        "assignment_completion": (0, 100)
    }

    for feature, value in values.items():

        try:
            number = float(value)

        except (TypeError, ValueError):

            raise ValueError(
                f"{feature} must be a valid number."
            )

        if not pd.notna(number):

            raise ValueError(
                f"{feature} must be a valid number."
            )

        minimum, maximum = limits[feature]

        if not minimum <= number <= maximum:

            raise ValueError(
                f"{feature} must be between "
                f"{minimum} and {maximum}."
            )


# =====================================
# PREDICT PERFORMANCE
# =====================================

def predict_performance(
    study_hours,
    attendance,
    previous_score,
    assignment_completion
):

    validate_input(
        study_hours,
        attendance,
        previous_score,
        assignment_completion
    )

    model = load_model()

    student_data = pd.DataFrame(
        [[
            float(study_hours),
            float(attendance),
            float(previous_score),
            float(assignment_completion)
        ]],
        columns=FEATURES
    )

    # Generate prediction
    prediction = model.predict(student_data)[0]

    # Generate probabilities
    probabilities = {}

    if hasattr(model, "predict_proba"):

        probability_values = model.predict_proba(
            student_data
        )[0]

        classes = model.classes_

        probabilities = {
            str(category): round(
                float(probability) * 100,
                2
            )
            for category, probability
            in zip(classes, probability_values)
        }

    return {
        "prediction": str(prediction),
        "probabilities": probabilities,
        "student_data": student_data.iloc[0].to_dict()
    }


# =====================================
# TEST PREDICTION
# =====================================

if __name__ == "__main__":

    try:

        result = predict_performance(
            study_hours=8,
            attendance=90,
            previous_score=85,
            assignment_completion=90
        )

        print("\nSTUDENT PERFORMANCE RESULT")
        print("==========================")

        print(
            "Predicted Performance:",
            result["prediction"]
        )

        print(
            "Probabilities:",
            result["probabilities"]
        )

        print(
            "Student Details:",
            result["student_data"]
        )

    except (ValueError, FileNotFoundError) as error:

        print("Error:", error)
