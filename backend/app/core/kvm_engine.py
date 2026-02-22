def create_vm(name, cpu, ram, disk):
    return {
        "vm": name,
        "cpu": cpu,
        "ram": ram,
        "disk": disk,
        "status": "running"
    }
