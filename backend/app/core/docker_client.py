import docker
import os
import logging

logger = logging.getLogger(__name__)

def get_docker_client():
    docker_host = os.environ.get("DOCKER_HOST")
    try:
        if docker_host:
            logger.info(f"Connecting to Docker via DOCKER_HOST: {docker_host}")
            return docker.DockerClient(base_url=docker_host)
        else:
            logger.info("Connecting to Docker via default socket")
            return docker.from_env()
    except Exception as e:
        logger.error(f"Failed to connect to Docker engine: {str(e)}")
        return None

client = get_docker_client()
