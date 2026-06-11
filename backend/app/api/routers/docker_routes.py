from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, WebSocket, WebSocketDisconnect
from typing import List, Dict
import json
import asyncio
from app.core.deps import get_current_active_user
from app.core.docker_client import client as docker_client
from app.schemas.docker import ContainerSummary, ContainerStats, VolumeSummary, NetworkSummary, ComposeRequest, ComposeDownRequest
from app.models.user import User

router = APIRouter()

def ensure_docker():
    if not docker_client:
        raise HTTPException(status_code=503, detail="Docker client not available")
    return docker_client

@router.get("/containers", response_model=List[ContainerSummary])
def list_containers(current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    containers = client.containers.list(all=True)
    return [
        ContainerSummary(
            id=c.short_id,
            name=c.name,
            status=c.status,
            image=c.image.tags[0] if c.image.tags else c.image.id,
            created=str(c.attrs['Created']),
            ports=c.attrs['NetworkSettings']['Ports'] or {}
        )
        for c in containers
    ]

@router.post("/containers/{container_id}/start")
def start_container(container_id: str, current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    try:
        container = client.containers.get(container_id)
        container.start()
        return {"message": f"Container {container_id} started"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/containers/{container_id}/stop")
def stop_container(container_id: str, current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    try:
        container = client.containers.get(container_id)
        container.stop()
        return {"message": f"Container {container_id} stopped"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/containers/{container_id}/restart")
def restart_container(container_id: str, current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    try:
        container = client.containers.get(container_id)
        container.restart()
        return {"message": f"Container {container_id} restarted"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/containers/{container_id}")
def delete_container(container_id: str, force: bool = False, current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    try:
        container = client.containers.get(container_id)
        container.remove(force=force)
        return {"message": f"Container {container_id} removed"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/volumes", response_model=List[VolumeSummary])
def list_volumes(current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    volumes = client.volumes.list()
    return [
        VolumeSummary(name=v.name, driver=v.attrs.get('Driver'), mountpoint=v.attrs.get('Mountpoint'))
        for v in volumes
    ]

@router.post("/volumes")
def create_volume(name: str, current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    try:
        volume = client.volumes.create(name=name)
        return {"message": f"Volume {name} created", "name": volume.name}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/volumes/{volume_name}")
def delete_volume(volume_name: str, current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    try:
        volume = client.volumes.get(volume_name)
        volume.remove()
        return {"message": f"Volume {volume_name} removed"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/networks", response_model=List[NetworkSummary])
def list_networks(current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    networks = client.networks.list()
    return [
        NetworkSummary(id=n.short_id, name=n.name, driver=n.attrs.get('Driver'), scope=n.attrs.get('Scope'))
        for n in networks
    ]

@router.post("/networks")
def create_network(name: str, driver: str = "bridge", current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    try:
        network = client.networks.create(name=name, driver=driver)
        return {"message": f"Network {name} created", "id": network.short_id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/networks/{network_id}")
def delete_network(network_id: str, current_user: User = Depends(get_current_active_user)):
    client = ensure_docker()
    try:
        network = client.networks.get(network_id)
        network.remove()
        return {"message": f"Network {network_id} removed"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.websocket("/containers/{container_id}/ws")
async def container_websocket(websocket: WebSocket, container_id: str):
    await websocket.accept()
    client = ensure_docker()
    try:
        container = client.containers.get(container_id)
        for line in container.logs(stream=True, tail=100):
            await websocket.send_text(line.decode('utf-8'))
    except WebSocketDisconnect:
        print(f"WebSocket disconnected for container {container_id}")
    except Exception as e:
        await websocket.send_text(f"Error: {str(e)}")
        await websocket.close()

from python_on_whales import docker as whales_docker

@router.post("/compose/up")
def compose_up(request: ComposeRequest, current_user: User = Depends(get_current_active_user)):
    import os
    import tempfile
    try:
        with tempfile.NamedTemporaryFile(mode='w', suffix='.yml', delete=False) as f:
            f.write(request.yaml_content)
            temp_file = f.name
        whales_docker.compose.up(detach=True, files=[temp_file], project_name=request.project_name)
        os.unlink(temp_file)
        return {"message": f"Compose project {request.project_name} started"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/compose/down")
def compose_down(request: ComposeDownRequest, current_user: User = Depends(get_current_active_user)):
    try:
        whales_docker.compose.down(project_name=request.project_name)
        return {"message": f"Compose project {request.project_name} stopped and removed"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
