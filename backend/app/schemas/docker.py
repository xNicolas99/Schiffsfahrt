from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class ContainerSummary(BaseModel):
    id: str
    name: str
    status: str
    image: str
    created: str
    ports: Dict[str, Any]

class ContainerStats(BaseModel):
    cpu_percent: float
    mem_usage: int
    mem_limit: int
    mem_percent: float

class VolumeSummary(BaseModel):
    name: str
    driver: str
    mountpoint: str

class NetworkSummary(BaseModel):
    id: str
    name: str
    driver: str
    scope: str

class ComposeRequest(BaseModel):
    project_name: str
    yaml_content: str

class ComposeDownRequest(BaseModel):
    project_name: str
