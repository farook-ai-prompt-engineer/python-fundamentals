from enum import Enum


class Status(Enum):
    STARTING = "starting"
    RUNNING = "running"
    STOPPED = "stopped"


print(Status.RUNNING.value)
