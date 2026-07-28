import json

data = {
    "name": "Farook",
    "skills": ["Python", "Linux", "Docker"],
    "address": {"city": "Thoothukudi", "country": "India"},
}

print(json.dumps(data, indent=4))
