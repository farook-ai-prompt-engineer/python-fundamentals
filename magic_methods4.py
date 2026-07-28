class Server:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Server: {self.name}"

    def __repr__(self):
        return f"Server('{self.name}')"


server = Server("web-01")

print(server)
print(repr(server))
