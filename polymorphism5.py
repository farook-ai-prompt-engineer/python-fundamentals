class Docker:

    def deploy(self):
        print("Docker Deployment")


class Kubernetes:

    def deploy(self):
        print("Kubernetes Deployment")


class AWS:

    def deploy(self):
        print("AWS Deployment")


def deployment(tool):
    tool.deploy()


deployment(Docker())
deployment(Kubernetes())
deployment(AWS())
