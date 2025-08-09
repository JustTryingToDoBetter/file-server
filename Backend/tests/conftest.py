import os
import tempfile
import shutil
import pathlib
import importlib
import contextlib

import pytest

# Configure test env BEFORE importing the app
TMPDIR = tempfile.mkdtemp(prefix="familycloud_test_")
os.environ.setdefault("DATABASE_URL", f"sqlite:///{os.path.join(TMPDIR, 'test.db')}")
os.environ.setdefault("UPLOAD_DIR", os.path.join(TMPDIR, "uploads"))
pathlib.Path(os.environ["UPLOAD_DIR"]).mkdir(parents=True, exist_ok=True)

# Import the app
app_module = importlib.import_module("app.main")  # ensure your app lives at app/main.py with variable `app`
app = getattr(app_module, "app")

# If your app doesn't auto-create tables, try to do it here
with contextlib.suppress(Exception):
    from sqlalchemy import create_engine
    from app.database import Base  # [Unverified] adjust if your Base is elsewhere
    engine = create_engine(os.environ["DATABASE_URL"], connect_args={"check_same_thread": False} if "sqlite" in os.environ["DATABASE_URL"] else {})
    Base.metadata.create_all(bind=engine)

from fastapi.testclient import TestClient

@pytest.fixture(scope="session")
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture(scope="session", autouse=True)
def _cleanup_after_session():
    # teardown
    yield
    shutil.rmtree(TMPDIR, ignore_errors=True)