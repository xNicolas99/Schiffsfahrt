import aiosmtplib
import logging
import dns.resolver
from email.message import EmailMessage
from app.core.database import SessionLocal
from app.models.smtp import SMTPSettings

logger = logging.getLogger(__name__)

async def discover_smtp_settings(email: str) -> dict:
    domain = email.split('@')[-1] if '@' in email else email

    common_providers = {
        "gmail.com": {"server": "smtp.gmail.com", "port": 587, "use_tls": True},
        "outlook.com": {"server": "smtp-mail.outlook.com", "port": 587, "use_tls": True},
        "hotmail.com": {"server": "smtp-mail.outlook.com", "port": 587, "use_tls": True},
        "yahoo.com": {"server": "smtp.mail.yahoo.com", "port": 587, "use_tls": True},
    }

    if domain in common_providers:
        return common_providers[domain]

    try:
        answers = dns.resolver.resolve(domain, 'MX')
        mx_records = sorted(answers, key=lambda x: x.preference)
        if mx_records:
            mx_target = str(mx_records[0].exchange).rstrip('.')
            return {"server": mx_target, "port": 587, "use_tls": True}
    except Exception as e:
        logger.error(f"DNS MX lookup failed for {domain}: {str(e)}")

    return {"server": f"smtp.{domain}", "port": 587, "use_tls": True}

async def send_email(subject: str, content: str):
    db = SessionLocal()
    try:
        settings = db.query(SMTPSettings).first()
        if not settings or not settings.is_enabled:
            return

        message = EmailMessage()
        message["From"] = settings.sender_email
        message["To"] = settings.recipient_email
        message["Subject"] = subject
        message.set_content(content)

        await aiosmtplib.send(
            message,
            hostname=settings.server,
            port=settings.port,
            username=settings.username,
            password=settings.password,
            start_tls=settings.use_tls,
        )
    except Exception as e:
        logger.error(f"Failed to send email: {str(e)}")
    finally:
        db.close()
