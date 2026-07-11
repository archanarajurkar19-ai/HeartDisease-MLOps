"""
trainer.py

Contains all model training functions.
"""

from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier


def train_logistic_regression(preprocessor, X_train, y_train, X, y):
    """
    Train Logistic Regression with GridSearchCV.
    """

    pipeline = Pipeline(
        [
            ("preprocessor", preprocessor),
            ("classifier", LogisticRegression(max_iter=1000)),
        ]
    )

    param_grid = {
        "classifier__C": [0.01, 0.1, 1, 10, 100],
        "classifier__solver": ["liblinear", "lbfgs"],
    }

    grid = GridSearchCV(
        pipeline,
        param_grid=param_grid,
        cv=5,
        scoring="accuracy",
        n_jobs=-1,
    )

    grid.fit(X_train, y_train)

    best_model = grid.best_estimator_

    cv_scores = cross_val_score(
        best_model,
        X,
        y,
        cv=5,
        scoring="accuracy",
    )

    return {
        "model": best_model,
        "grid": grid,
        "cv_scores": cv_scores,
    }


def train_random_forest(preprocessor, X_train, y_train, X, y):
    """
    Train Random Forest with GridSearchCV.
    """

    pipeline = Pipeline(
        [
            (
                "preprocessor",
                preprocessor,
            ),
            (
                "classifier",
                RandomForestClassifier(random_state=42),
            ),
        ]
    )

    param_grid = {
        "classifier__n_estimators": [100, 200],
        "classifier__max_depth": [None, 5, 10],
        "classifier__min_samples_split": [2, 5],
    }

    grid = GridSearchCV(
        pipeline,
        param_grid=param_grid,
        cv=5,
        scoring="accuracy",
        n_jobs=-1,
    )

    grid.fit(X_train, y_train)

    best_model = grid.best_estimator_

    cv_scores = cross_val_score(
        best_model,
        X,
        y,
        cv=5,
        scoring="accuracy",
    )

    return {
        "model": best_model,
        "grid": grid,
        "cv_scores": cv_scores,
    }


def select_best_model(lr_cv, rf_cv, lr_model, rf_model):
    """
    Select best model based on mean CV accuracy.
    """

    if rf_cv.mean() > lr_cv.mean():
        return rf_model, "random_forest.pkl"

    return lr_model, "logistic_regression.pkl"
