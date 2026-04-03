from typing import Generator

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from pytest import fixture

from app.dependency import get_db
from app.db import Base
from main import app

TEST_DATABASE_URL = "sqlite:///tests/test_tasks.db"

engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})

TestSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_test_db() -> Generator[Session, None, None]:
    db = TestSession()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = get_test_db()

@fixture()
def client():
    yield TestClient(app)


@fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@fixture()
def db_session() -> Generator[Session, None, None]:
    db = TestSession()
    try:
        yield db
    finally:
        db.close()
