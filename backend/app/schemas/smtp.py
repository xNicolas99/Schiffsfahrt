from pydantic import BaseModel, ConfigDict

class SMTPSettingsBase(BaseModel):
    server: str
    port: int
    use_tls: bool
    username: str
    password: str
    sender_email: str
    recipient_email: str
    is_enabled: bool

class SMTPSettingsUpdate(SMTPSettingsBase):
    pass

class SMTPSettingsResponse(SMTPSettingsBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class AutoDiscoveryRequest(BaseModel):
    email: str
