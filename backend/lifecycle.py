from fastapi import HTTPException

from backend.infrastructure import nodes
from backend.provisioning import virtual_machines, allocation_lock


def get_vm(vm_id: int):
    with allocation_lock:
        if vm_id not in virtual_machines:
            raise HTTPException(
                status_code=404,
                detail="Virtual machine not found"
            )

        return virtual_machines[vm_id].copy()


def start_vm(vm_id: int):
    with allocation_lock:
        vm = virtual_machines.get(vm_id)

        if not vm:
            raise HTTPException(404, "Virtual machine not found")

        if vm["status"] == "running":
            raise HTTPException(409, "VM is already running")

        vm["status"] = "running"

        return vm.copy()


def stop_vm(vm_id: int):
    with allocation_lock:
        vm = virtual_machines.get(vm_id)

        if not vm:
            raise HTTPException(404, "Virtual machine not found")

        if vm["status"] == "stopped":
            raise HTTPException(409, "VM is already stopped")

        vm["status"] = "stopped"

        return vm.copy()


def reboot_vm(vm_id: int):
    with allocation_lock:
        vm = virtual_machines.get(vm_id)

        if not vm:
            raise HTTPException(404, "Virtual machine not found")

        if vm["status"] != "running":
            raise HTTPException(
                409,
                "Cannot reboot a stopped VM"
            )

        vm["reboot_count"] = vm.get("reboot_count", 0) + 1

        return vm.copy()


def delete_vm(vm_id: int):
    with allocation_lock:
        vm = virtual_machines.get(vm_id)

        if not vm:
            raise HTTPException(404, "Virtual machine not found")

        if vm["status"] == "running":
            raise HTTPException(
                409,
                "Stop the VM before deleting it"
            )

        node = nodes[vm["node"]]

        # Return allocated resources to the node
        node["cpu"] += vm["cpu_cores"]
        node["memory"] += vm["memory_gb"]
        node["storage"] += vm["storage_gb"]

        del virtual_machines[vm_id]

        return {
            "message": "VM deleted successfully",
            "vm_id": vm_id,
            "resources_reclaimed": {
                "cpu_cores": vm["cpu_cores"],
                "memory_gb": vm["memory_gb"],
                "storage_gb": vm["storage_gb"]
            }
        }