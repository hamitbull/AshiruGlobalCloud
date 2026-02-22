def create_container(image="ubuntu", name="vm1", cpu=1, ram=512):
    return {
        "container": name,
        "image": image,
        "cpu": cpu,
        "ram": ram,
        "status": "running"
    }

def stop_container(name):
    return {"container": name, "status": "stopped"}
