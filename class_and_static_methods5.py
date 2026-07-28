class DockerUtils:

    @staticmethod
    def image_name():
        return "nginx:latest"


print(DockerUtils.image_name())
