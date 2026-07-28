class Docker:

    def run(self):
        print("Docker Container Running")


class Kubernetes:

    def run(self):
        print("Kubernetes Pod Running")


def start(service):
    service.run()


docker = Docker()
kubernetes = Kubernetes()

start(docker)
start(kubernetes)
