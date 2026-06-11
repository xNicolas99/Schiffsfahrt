import os
import pytest
import shutil

os.environ["CONFIG_DIR"] = "./test_config"

@pytest.fixture(scope="session", autouse=True)
def setup_test_env():
    os.makedirs("./test_config", exist_ok=True)
    yield
    if os.path.exists("./test_config"):
        shutil.rmtree("./test_config")

@pytest.fixture(autouse=True)
def clean_db():
    os.makedirs("./test_config", exist_ok=True)
    from app.core.database import Base, engine, SessionLocal
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    from app.core.init_db import init_db
    db = SessionLocal()
    init_db(db)
    db.close()
