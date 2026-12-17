from pathlib import Path

# Project root directory
ROOT_DIR = Path(__file__).resolve().parent.parent

# Data & artifact paths
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_PATH = DATA_DIR / "raw" / "kc_house_data.csv"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
MODELS_DIR = ROOT_DIR / "models"

# Reproducibility & splitting
RANDOM_STATE = 42
TEST_SIZE = 0.2

# Target and core feature groups (adjust once you inspect your CSV)
TARGET_COL = "price"
NUMERIC_FEATURES = ["sqft_living", "bedrooms", "bathrooms"]
CATEGORICAL_FEATURES = ["zipcode"]
