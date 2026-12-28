from pydantic import BaseModel, Field
from typing import Literal


class VMCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    operating_system: Literal[
        "ubuntu-24.04",
        "debian-12",
        "windows-server-2022"
    ]
    cpu_cores: int = Field(ge=1, le=64)
    memory_gb: int = Field(ge=1, le=256)
    storage_gb: int = Field(ge=10, le=2000)
    network: Literal[
        "development",
        "staging",
        "production"
    ]