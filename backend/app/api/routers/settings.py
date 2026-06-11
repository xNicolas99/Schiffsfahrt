from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.settings import SystemSettings
from app.schemas.settings import SystemSettingsUpdate, SystemSettingsResponse
from app.core.deps import get_current_active_user
from app.core.watchtower import update_scheduler_interval
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=SystemSettingsResponse)
def get_settings(db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    settings = db.query(SystemSettings).first()
    if not settings:
        settings = SystemSettings()
        db.add(settings)
        db.commit()
        db.refresh(settings)
    return settings

@router.put("/", response_model=SystemSettingsResponse)
def update_settings(
    settings_in: SystemSettingsUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    settings = db.query(SystemSettings).first()
    if not settings:
        settings = SystemSettings()
        db.add(settings)

    old_interval = settings.watchtower_interval

    for var, value in vars(settings_in).items():
        setattr(settings, var, value)

    db.commit()
    db.refresh(settings)

    if old_interval != settings.watchtower_interval:
        update_scheduler_interval(settings.watchtower_interval)

    return settings
