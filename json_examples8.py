import json

response = """
{
    "pod_name":"nginx-123",
    "status":"Running",
    "node":"worker-01"
}
"""

pod = json.loads(response)

print(pod["pod_name"])

print(pod["status"])
