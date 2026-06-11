import asyncio
import logging
from app.core.docker_client import get_docker_client
from app.core.smtp_client import send_email

logger = logging.getLogger(__name__)

async def tail_logs(client, container_id, lines=20) -> str:
    try:
        container = client.containers.get(container_id)
        loop = asyncio.get_event_loop()
        logs_bytes = await loop.run_in_executor(None, lambda: container.logs(tail=lines))
        return logs_bytes.decode('utf-8')
    except Exception as e:
        return f"Could not fetch logs: {str(e)}"

async def listen_for_docker_events():
    client = get_docker_client()
    if not client:
        logger.error("Event Listener: Docker client not available")
        return

    logger.info("Started listening for Docker events...")
    loop = asyncio.get_event_loop()

    def event_generator():
        for event in client.events(decode=True):
            yield event

    gen = event_generator()

    while True:
        try:
            event = await loop.run_in_executor(None, next, gen)

            if event.get('Type') == 'container':
                action = event.get('Action')
                if action in ['die', 'oom', 'kill']:
                    attributes = event.get('Actor', {}).get('Attributes', {})
                    container_name = attributes.get('name', 'Unknown')
                    container_id = event.get('id', 'Unknown')

                    if action == 'die':
                        exit_code = attributes.get('exitCode', '0')
                        if exit_code == '0':
                            continue

                    logger.warning(f"Container {container_name} ({container_id}) triggered event '{action}'")

                    logs = await tail_logs(client, container_id)

                    subject = f"🚨 YachtPlus V2 Alert: Container {container_name} crashed!"
                    content = f"Container {container_name} ({container_id}) has triggered a '{action}' event.\nExit Code: {attributes.get('exitCode', 'N/A')}\n\nLast 20 log lines:\n--------------------------------------------------\n{logs}\n--------------------------------------------------\n"
                    await send_email(subject, content)

        except Exception as e:
            logger.error(f"Error processing docker event: {str(e)}")
            await asyncio.sleep(5)
