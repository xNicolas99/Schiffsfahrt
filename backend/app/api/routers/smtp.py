from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.smtp import SMTPSettings
from app.schemas.smtp import SMTPSettingsUpdate, SMTPSettingsResponse, AutoDiscoveryRequest
from app.core.deps import get_current_active_user
from app.core.smtp_client import discover_smtp_settings
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=SMTPSettingsResponse)
def get_settings(db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    settings = db.query(SMTPSettings).first()
    if not settings:
        settings = SMTPSettings()
        db.add(settings)
        db.commit()
        db.refresh(settings)
    return settings

@router.put("/", response_model=SMTPSettingsResponse)
def update_settings(
    settings_in: SMTPSettingsUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    settings = db.query(SMTPSettings).first()
    if not settings:
        settings = SMTPSettings()
        db.add(settings)

    for var, value in vars(settings_in).items():
        setattr(settings, var, value)

    db.commit()
    db.refresh(settings)
    return settings

@router.post("/autodiscover")
async def autodiscover_smtp(request: AutoDiscoveryRequest, current_user: User = Depends(get_current_active_user)):
    result = await discover_smtp_settings(request.email)
    return result
