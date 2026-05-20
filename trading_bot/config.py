from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
RESULTS_DIR = ROOT_DIR / "results"

DATA_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

DEFAULT_BACKTEST_WINDOW_DAYS = 365
HIGH_RISK_SELECTION_THRESHOLD = {
    "sharpe": 0.8,
    "win_rate": 0.55,
    "max_drawdown": 0.30,
    "profit_factor": 1.5,
}
