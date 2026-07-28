class Server:

    company = "OpenAI"

    def __init__(self, hostname):
        self.hostname = hostname

    def show_hostname(self):
        print(self.hostname)

    @classmethod
    def show_company(cls):
        print(cls.company)

    @staticmethod
    def default_port():
        return 8080


server = Server("web-01")

server.show_hostname()

Server.show_company()

print(Server.default_port())
