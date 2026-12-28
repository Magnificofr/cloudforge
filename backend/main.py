from fastapi import FastAPI

from backend.infrastructure import nodes, get_cluster_resources
from backend.schemas import VMCreate
from backend.provisioning import (
    provision_vm,
    virtual_machines,
    allocation_lock
)

app = FastAPI(
    title="CloudForge",
    description="Self-Service Private Cloud Provisioning Platform",
    version="1.0.0"
)


# Application endpoints

@app.get("/")
def home():
    return {
        "message": "Welcome to CloudForge",
        "status": "Online"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Infrastructure endpoints

@app.get("/cluster/nodes", tags=["Infrastructure"])
def list_nodes():
    with allocation_lock:
        return {name: node.copy() for name, node in nodes.items()}


@app.get("/cluster/resources", tags=["Infrastructure"])
def cluster_resources():
    with allocation_lock:
        return get_cluster_resources()


# Virtual machine endpoints

@app.post("/vms", tags=["Virtual Machines"], status_code=201)
def create_vm(request: VMCreate):
    return provision_vm(request)


@app.get("/vms", tags=["Virtual Machines"])
def list_vms():
    with allocation_lock:
        return list(virtual_machines.values())