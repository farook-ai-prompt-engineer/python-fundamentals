def server(**config):
    print(config["host"])
    print(config["port"])


server(host="localhost", port=8080)
