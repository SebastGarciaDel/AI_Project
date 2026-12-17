from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import StandardScaler


DATA_PATH = Path(__file__).with_name("products.csv")
FEATURE_COLUMNS = ["feature1", "feature2", "feature3"]
LABEL_COLUMN = "label"

_model: Pipeline | None = None


def train_model() -> tuple[Pipeline, float]:
    """Train the recommender and return the fitted model and test accuracy."""
    products = pd.read_csv(DATA_PATH)
    features = products[FEATURE_COLUMNS]
    labels = products[LABEL_COLUMN]

    features_train, features_test, labels_train, labels_test = train_test_split(
        features,
        labels,
        test_size=0.25,
        random_state=42,
        stratify=labels,
    )

    model = make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5),
    )
    model.fit(features_train, labels_train)
    accuracy = accuracy_score(labels_test, model.predict(features_test))
    model.fit(features, labels)
    return model, accuracy


def recommend(feature1: float, feature2: float, feature3: float) -> str:
    """Return the product label predicted for the supplied feature values."""
    global _model

    if _model is None:
        _model, _ = train_model()

    product = pd.DataFrame(
        [[feature1, feature2, feature3]],
        columns=FEATURE_COLUMNS,
    )
    return str(_model.predict(product)[0])


def main() -> None:
    global _model

    _model, accuracy = train_model()
    print(f"Precisión (accuracy): {accuracy:.2%}")
    print(f"Recomendación de ejemplo: {recommend(2.0, 2.5, 1.5)}")


if __name__ == "__main__":
    main()