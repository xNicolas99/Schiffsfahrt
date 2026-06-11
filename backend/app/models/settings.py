from sqlalchemy import Column, Integer, String, Boolean, Text
from app.core.database import Base

class SystemSettings(Base):
    __tablename__ = "system_settings"

    id = Column(Integer, primary_key=True, index=True)
    watchtower_interval = Column(Integer, default=24)
    watchtower_enabled = Column(Boolean, default=True)
    watchtower_cleanup = Column(Boolean, default=True)
    watchtower_blacklist = Column(Text, default="")
