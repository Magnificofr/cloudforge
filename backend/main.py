from backend.lifecycle import (
    get_vm,
    start_vm,
    stop_vm,
    reboot_vm,
    delete_vm
)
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
        # VM Lifecycle Management

@app.get("/vms/{vm_id}", tags=["VM Lifecycle"])
def retrieve_vm(vm_id: int):
    return get_vm(vm_id)


@app.post("/vms/{vm_id}/start", tags=["VM Lifecycle"])
def power_on_vm(vm_id: int):
    return start_vm(vm_id)


@app.post("/vms/{vm_id}/stop", tags=["VM Lifecycle"])
def power_off_vm(vm_id: int):
    return stop_vm(vm_id)


@app.post("/vms/{vm_id}/reboot", tags=["VM Lifecycle"])
def restart_vm(vm_id: int):
    return reboot_vm(vm_id)


@app.delete("/vms/{vm_id}", tags=["VM Lifecycle"])
def remove_vm(vm_id: int):
    return delete_vm(vm_id)