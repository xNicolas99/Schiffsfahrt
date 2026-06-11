from sqlalchemy import Column, Integer, String, Boolean
from app.core.database import Base

class SMTPSettings(Base):
    __tablename__ = "smtp_settings"

    id = Column(Integer, primary_key=True, index=True)
    server = Column(String, default="")
    port = Column(Integer, default=587)
    use_tls = Column(Boolean, default=True)
    username = Column(String, default="")
    password = Column(String, default="")
    sender_email = Column(String, default="")
    recipient_email = Column(String, default="")
    is_enabled = Column(Boolean, default=False)
