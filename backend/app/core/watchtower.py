import logging
from apscheduler.schedulers.background import BackgroundScheduler
from app.core.docker_client import get_docker_client
from app.core.database import SessionLocal
from app.models.settings import SystemSettings

logger = logging.getLogger(__name__)
scheduler = BackgroundScheduler()

def check_for_updates():
    client = get_docker_client()
    if not client:
        return

    db = SessionLocal()
    try:
        settings = db.query(SystemSettings).first()
        if not settings or not settings.watchtower_enabled:
            return

        blacklist = [b.strip() for b in settings.watchtower_blacklist.split(',')] if settings.watchtower_blacklist else []

        containers = client.containers.list()
        for container in containers:
            if container.name in blacklist:
                continue

            image_name = container.image.tags[0] if container.image.tags else None
            if not image_name:
                continue

            try:
                registry_data = client.images.get_registry_data(image_name)
                remote_digest = registry_data.id
                local_digests = container.image.attrs.get('RepoDigests', [])

                needs_update = True
                for digest in local_digests:
                    if remote_digest in digest:
                        needs_update = False
                        break

                if needs_update:
                    client.images.pull(image_name)
            except Exception as e:
                logger.error(f"Watchtower error: {str(e)}")
    finally:
        db.close()

def start_scheduler():
    db = SessionLocal()
    try:
        settings = db.query(SystemSettings).first()
        if not settings:
            settings = SystemSettings()
            db.add(settings)
            db.commit()
        interval = settings.watchtower_interval
    except Exception:
        interval = 24
    finally:
        db.close()

    scheduler.add_job(check_for_updates, 'interval', hours=interval, id='watchtower_job', replace_existing=True)
    scheduler.start()

def update_scheduler_interval(hours: int):
    scheduler.reschedule_job('watchtower_job', trigger='interval', hours=hours)
