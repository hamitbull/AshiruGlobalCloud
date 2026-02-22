from fastapi import APIRouter
from app.core.docker_engine import create_container, stop_container
from app.core.kvm_engine import create_vm

router = APIRouter(prefix="/cloud", tags=["Cloud"])

@router.post("/vm/docker")
def docker_vm(name: str, cpu: int = 1, ram: int = 512):
    return create_container(name=name, cpu=cpu, ram=ram)

@router.post("/vm/kvm")
def kvm_vm(name: str, cpu: int, ram: int, disk: int):
    return create_vm(name, cpu, ram, disk)

@router.post("/vm/stop")
def stop_vm(name: str):
    return stop_container(name)
