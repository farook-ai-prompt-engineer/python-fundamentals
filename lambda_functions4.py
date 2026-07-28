servers = [
    {"name": "web-01", "cpu": 4},
    {"name": "db-01", "cpu": 8},
    {"name": "cache-01", "cpu": 2},
]

result = sorted(servers, key=lambda server: server["cpu"])

print(result)
