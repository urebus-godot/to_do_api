from sqlalchemy.orm import Session

from app.models import User

def get_user(db: Session, username: str) -> User | None:
    return db.query(User).filter(User.username == username).scalar()

def create_user(db: Session, username: str, description: str) -> User:
    user = User(username=username, description=description)
    db.add(user)
    db.flush()
    return user