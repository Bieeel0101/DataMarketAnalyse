import os
import pathlib
import sys

project_root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

os.environ["DATABASE_URL"] = "sqlite:///./backend_test.db"

from backend.app.main import app, health
from backend.database.seed.seed_runner import run_seed
from backend.app.api.v1.routes.markets import list_markets
from backend.app.core.database import SessionLocal


def setup_module():
    # initialize sqlite DB and seed
    run_seed()


def test_health():
    assert health()["status"] == "ok"


def test_markets():
    db = SessionLocal()
    results = list_markets(db=db)
    assert isinstance(results, list)
    assert len(results) >= 5
