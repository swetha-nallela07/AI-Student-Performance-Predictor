
import pickle
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer


# =====================================
# FILE CONFIGURATION
# =====================================

BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "student_data.csv"
MODEL_PATH = BASE_DIR / "trained_model.pkl"

FEATURES = [
    "study_hours",
    "attendance",
    "previous_score",
    "assignment_completion"
]

TARGET = "performance"

EXPECTED_CATEGORIES = ["Low", "Medium", "High"]


# =====================================
# LOAD DATASET
# =====================================

def load_dataset():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    data = pd.read_csv(DATASET_PATH)

    print("Dataset loaded successfully.")
    print("Dataset shape:", data.shape)

    return data


# =====================================
# PREPARE DATA
# =====================================

def prepare_data(data):

    required_columns = FEATURES + [TARGET]

    missing_columns = [
        column
        for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing dataset columns: {missing_columns}"
        )

    data = data[required_columns].copy()

    # Convert input features to numeric
    for column in FEATURES:

        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    # Clean target labels
    data[TARGET] = (
        data[TARGET]
        .astype("string")
        .str.strip()
    )

    data = data.dropna(subset=[TARGET])

    # Remove rows where all input features are missing
    data = data.dropna(
        subset=FEATURES,
        how="all"
    )

    # Check feature ranges
    limits = {
        "study_hours": (0, 24),
        "attendance": (0, 100),
        "previous_score": (0, 100),
        "assignment_completion": (0, 100)
    }

    for column, (minimum, maximum) in limits.items():

        invalid = (
            data[column].notna()
            & (
                (data[column] < minimum)
                | (data[column] > maximum)
            )
        )

        if invalid.any():

            raise ValueError(
                f"Invalid values found in {column}. "
                f"Expected values between {minimum} and {maximum}."
            )

    # Features and target
    X = data[FEATURES]

    y = data[TARGET].astype(str)

    # Check categories
    unknown_categories = (
        set(y.unique()) - set(EXPECTED_CATEGORIES)
    )

    if unknown_categories:

        raise ValueError(
            f"Unexpected performance categories: {unknown_categories}"
        )

    if y.nunique() != 3:

        raise ValueError(
            "Dataset must contain Low, Medium and High categories."
        )

    # Display class distribution
    print("\nPerformance category distribution:")
    print(y.value_counts())

    return X, y


# =====================================
# TRAIN MODEL
# =====================================

def train_model(X, y):

    class_counts = y.value_counts()

    if class_counts.min() < 2:

        raise ValueError(
            "Each performance category needs at least "
            "two records for stratified training."
        )

    # Use 25% for testing
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    print("\nTraining records:", len(X_train))
    print("Testing records:", len(X_test))

    # Machine Learning pipeline
    model = Pipeline([

        (
            "imputer",
            SimpleImputer(
                strategy="median",
                keep_empty_features=True
            )
        ),

        (
            "classifier",
            RandomForestClassifier(
                n_estimators=300,
                max_depth=6,
                min_samples_split=4,
                min_samples_leaf=2,
                random_state=42,
                class_weight="balanced"
            )
        )

    ])

    # Train
    model.fit(X_train, y_train)

    # =================================
    # MODEL EVALUATION
    # =================================

    predictions = model.predict(X_test)

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    print("\n=================================")
    print("MODEL EVALUATION")
    print("=================================")

    print(f"Accuracy: {accuracy * 100:.2f}%")

    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            predictions,
            labels=EXPECTED_CATEGORIES,
            zero_division=0
        )
    )

    print("\nConfusion Matrix:")

    matrix = confusion_matrix(
        y_test,
        predictions,
        labels=EXPECTED_CATEGORIES
    )

    print(
        pd.DataFrame(
            matrix,
            index=EXPECTED_CATEGORIES,
            columns=EXPECTED_CATEGORIES
        )
    )

    return model


# =====================================
# SAVE MODEL
# =====================================

def save_model(model):

    with open(MODEL_PATH, "wb") as file:

        pickle.dump(
            model,
            file
        )

    print("\nModel saved successfully!")
    print("Saved as:", MODEL_PATH)


# =====================================
# MAIN EXECUTION
# =====================================

def main():

    print("AI STUDENT PERFORMANCE PREDICTOR")
    print("=================================")

    print("Training started...\n")

    data = load_dataset()

    X, y = prepare_data(data)

    model = train_model(X, y)

    save_model(model)

    print("\nTraining completed successfully!")


if __name__ == "__main__":

    main()
