"""Training pipeline scaffold for BACPRO-ML (CPU-only)."""

from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.feature_selection import SelectKBest, VarianceThreshold, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import RobustScaler
import lightgbm as lgb
import xgboost as xgb


def build_preprocessor(k_best: int = 1000) -> Pipeline:
    return Pipeline([
        ("scaler", RobustScaler()),
        ("variance", VarianceThreshold(threshold=0.001)),
        ("select", SelectKBest(score_func=f_classif, k=k_best)),
    ])


def build_base_models(random_state: int = 42) -> list:
    xgb_clf = xgb.XGBClassifier(
        tree_method="hist",
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        random_state=random_state,
        n_jobs=-1,
        eval_metric="logloss",
    )
    lgb_clf = lgb.LGBMClassifier(
        device="cpu",
        n_estimators=300,
        num_leaves=31,
        learning_rate=0.05,
        random_state=random_state,
        n_jobs=-1,
        verbose=-1,
    )
    rf_clf = RandomForestClassifier(
        n_estimators=500,
        max_depth=20,
        random_state=random_state,
        n_jobs=-1,
    )
    lr_clf = LogisticRegression(
        C=2.0,
        class_weight="balanced",
        max_iter=3000,
        random_state=random_state,
    )
    return [
        ("xgb", xgb_clf),
        ("lgb", lgb_clf),
        ("rf", rf_clf),
        ("lr", lr_clf),
    ]


def build_soft_vote_ensemble(random_state: int = 42) -> VotingClassifier:
    return VotingClassifier(estimators=build_base_models(random_state), voting="soft")


if __name__ == "__main__":
    print("BACPRO-ML pipeline initialized (CPU-only mode).")
    print("Load neuralbioinfo/bacterial_promoters and run feature extraction from src/features.py.")
