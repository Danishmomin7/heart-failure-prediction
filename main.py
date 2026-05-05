import argparse
import os
import pickle
from typing import Any, cast

import numpy as np
import pandas as pd
from numpy.typing import NDArray
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, classification_report,  # type: ignore
                             confusion_matrix, roc_auc_score)
from sklearn.model_selection import train_test_split  # type: ignore
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


DEFAULT_CSV_PATH = r'C:\Users\danish raju momin\Downloads\heart_failure.csv'


def load_dataset(csv_path: str) -> pd.DataFrame:
    if os.path.exists(csv_path):
        path = csv_path
    else:
        local_path = os.path.join(os.getcwd(), 'heart_failure.csv')
        if os.path.exists(local_path):
            path = local_path
        else:
            raise FileNotFoundError(
                f"Dataset not found at {csv_path} or {local_path}. "
                "Please copy heart_failure.csv into the project folder or provide the correct path."
            )

    print(f"Loading dataset from: {path}")
    df = pd.read_csv(path)
    print("Dataset loaded successfully.")
    return df


def show_dataset_summary(df: pd.DataFrame) -> None:
    print("\n=== Dataset Summary ===")
    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())
    print("\nData types:")
    print(df.dtypes)
    print("\nTarget distribution:")
    print(df['HeartDisease'].value_counts(normalize=True).rename('proportion'))
    print("\nFirst 5 rows:")
    print(df.head())
    print("\nMissing values per column:")
    print(df.isna().sum())


def build_pipeline() -> Pipeline:
    numeric_features = ['Age', 'RestingBP', 'Cholesterol', 'MaxHR', 'Oldpeak']
    categorical_features = [
        'Sex', 'ChestPainType', 'FastingBS', 'RestingECG',
        'ExerciseAngina', 'ST_Slope'
    ]

    numeric_transformer = StandardScaler()
    categorical_transformer = OneHotEncoder(handle_unknown='ignore', sparse_output=False)

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features),
        ]
    )

    pipeline = Pipeline(
        steps=[
            ('preprocessor', preprocessor),
            ('classifier', RandomForestClassifier(random_state=42, n_estimators=200))
        ]
    )
    return pipeline


def train_and_evaluate(df: pd.DataFrame, save_model_path: str | None = None) -> None:
    X: pd.DataFrame = df.drop(columns=['HeartDisease'])
    y: pd.Series[Any] = df['HeartDisease']

    split_result: list[Any] = train_test_split(  # type: ignore
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    X_train: pd.DataFrame = cast(pd.DataFrame, split_result[0])
    X_test: pd.DataFrame = cast(pd.DataFrame, split_result[1])
    y_train: pd.Series[Any] = cast(pd.Series, split_result[2])
    y_test: pd.Series[Any] = cast(pd.Series, split_result[3])

    pipeline = build_pipeline()
    print("\nTraining the model...")
    pipeline.fit(X_train, y_train)  # type: ignore

    y_pred: NDArray[np.int_] = cast(NDArray[np.int_], pipeline.predict(X_test))  # type: ignore
    y_prob: NDArray[np.floating[Any]] = cast(
        NDArray[np.floating[Any]], pipeline.predict_proba(X_test)[:, 1]  # type: ignore
    )

    accuracy: float = float(accuracy_score(y_test, y_pred))
    roc_auc: float = float(roc_auc_score(y_test, y_prob))
    report_result: str | dict[str, Any] = classification_report(  # type: ignore
        y_test, y_pred, target_names=['No Heart Disease', 'Heart Disease']
    )
    report: str = report_result if isinstance(report_result, str) else str(report_result)
    conf_mat: NDArray[np.int_] = cast(NDArray[np.int_], confusion_matrix(y_test, y_pred))

    print("\n=== Model Evaluation ===")
    print("Accuracy:", round(accuracy, 4))
    print("ROC AUC:", round(roc_auc, 4))
    print("\nClassification report:")
    print(report)
    print("Confusion matrix:")
    print(conf_mat)

    if save_model_path:
        with open(save_model_path, 'wb') as f:
            pickle.dump(pipeline, f)
        print(f"\nSaved trained model to: {save_model_path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description='Heart Failure Prediction Project'
    )
    parser.add_argument(
        '--csv', type=str, default=DEFAULT_CSV_PATH,
        help='Path to the heart_failure.csv file'
    )
    parser.add_argument(
        '--save-model', type=str, default='heart_failure_model.pkl',
        help='File path to save the trained model'
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    df = load_dataset(args.csv)
    show_dataset_summary(df)
    train_and_evaluate(df, save_model_path=args.save_model)


if __name__ == '__main__':
    main()
