from pydantic import BaseModel, ConfigDict

class SystemSettingsBase(BaseModel):
    watchtower_interval: int
    watchtower_enabled: bool
    watchtower_cleanup: bool
    watchtower_blacklist: str

class SystemSettingsUpdate(SystemSettingsBase):
    pass

class SystemSettingsResponse(SystemSettingsBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
