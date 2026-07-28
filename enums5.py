from enum import Enum


class DeploymentStatus(Enum):
    PENDING = "pending"
    DEPLOYING = "deploying"
    SUCCESS = "success"
    FAILED = "failed"


status = DeploymentStatus.SUCCESS

print(status.value)
