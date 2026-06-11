from sqlalchemy.orm import Session
from app.core.security import get_password_hash
from app.models.user import User

def init_db(db: Session) -> None:
    user = db.query(User).filter(User.username == "admin").first()
    if not user:
        admin_user = User(
            username="admin",
            hashed_password=get_password_hash("admin"),
            requires_password_change=True,
            is_2fa_enabled=False
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
