from abc import ABC
from abc import abstractmethod


class DeploymentTool(ABC):

    @abstractmethod
    def deploy(self):
        pass


class Docker(DeploymentTool):

    def deploy(self):
        print("Docker Deployment")


class Kubernetes(DeploymentTool):

    def deploy(self):
        print("Kubernetes Deployment")


Docker().deploy()
Kubernetes().deploy()
