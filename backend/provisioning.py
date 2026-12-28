from fastapi import HTTPException
from threading import Lock
from itertools import count

from backend.infrastructure import nodes
from backend.schemas import VMCreate


virtual_machines = {}
vm_ids = count(100)
allocation_lock = Lock()


def provision_vm(request: VMCreate):
    with allocation_lock:

        # Prevent duplicate VM names
        for vm in virtual_machines.values():
            if vm["name"].lower() == request.name.lower():
                raise HTTPException(
                    status_code=409,
                    detail="VM name already exists"
                )

        # Identify eligible nodes
        eligible_nodes = {}

        for name, node in nodes.items():
            if (
                node["status"] == "online"
                and node["cpu"] >= request.cpu_cores
                and node["memory"] >= request.memory_gb
                and node["storage"] >= request.storage_gb
            ):
                eligible_nodes[name] = node

        if not eligible_nodes:
            raise HTTPException(
                status_code=409,
                detail="Insufficient resources on available nodes"
            )

        # Select the node with the most available RAM
        selected_node = max(
            eligible_nodes,
            key=lambda name: eligible_nodes[name]["memory"]
        )

        node = nodes[selected_node]

        # Allocate resources
        node["cpu"] -= request.cpu_cores
        node["memory"] -= request.memory_gb
        node["storage"] -= request.storage_gb

        # Generate VM ID
        vm_id = next(vm_ids)

        vm = {
            "vm_id": vm_id,
            "name": request.name,
            "operating_system": request.operating_system,
            "cpu_cores": request.cpu_cores,
            "memory_gb": request.memory_gb,
            "storage_gb": request.storage_gb,
            "network": request.network,
            "node": selected_node,
            "status": "running",
            "mode": "simulation"
        }

        virtual_machines[vm_id] = vm

        return vm