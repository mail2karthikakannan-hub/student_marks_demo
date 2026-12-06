"""Shared constants for the app, so no value is repeated in two files."""

import os
from pathlib import Path

# --- Paths
BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "model.pkl"
DB_PATH = Path(os.getenv("DB_PATH", BASE_DIR / "marks.db"))  # override via env if needed

# --- Rules
PASS_MARK = 40  # marks at or above this are a "Pass"
HISTORY_LIMIT = 10  # rows shown in "Recent predictions"
LEADERBOARD_LIMIT = 5  # rows shown in the leaderboard
