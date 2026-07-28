from enum import Enum


class Status(Enum):
    RUNNING = "running"
    STOPPED = "stopped"


server_status = Status.RUNNING

if server_status == Status.RUNNING:
    print("Server இயங்குகிறது")
