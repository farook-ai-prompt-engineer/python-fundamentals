class Server:

    def __init__(self, hostname):
        self.hostname = hostname


class WebServer(Server):

    def __init__(self, hostname, port):
        super().__init__(hostname)
        self.port = port


server = WebServer("web-01", 8080)

print(server.hostname)
print(server.port)
