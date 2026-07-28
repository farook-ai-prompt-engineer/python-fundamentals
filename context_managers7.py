class KubernetesConnection:

    def __enter__(self):
        print("Kubernetes Connected")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Kubernetes Connection Closed")


with KubernetesConnection():

    print("Pods பட்டியல் பெறப்படுகிறது")
