nodes = {
    "pve01": {
        "cpu": 32,
        "memory": 128,
        "storage": 2000,
        "status": "online"
    },
    "pve02": {
        "cpu": 32,
        "memory": 128,
        "storage": 2000,
        "status": "online"
    },
    "pve03": {
        "cpu": 32,
        "memory": 128,
        "storage": 2000,
        "status": "online"
    }
}


def get_cluster_resources():
    return {
        "total_nodes": len(nodes),
        "total_cpu": sum(n["cpu"] for n in nodes.values()),
        "total_memory_gb": sum(
            n["memory"] for n in nodes.values()
        ),
        "total_storage_gb": sum(
            n["storage"] for n in nodes.values()
        )
    }