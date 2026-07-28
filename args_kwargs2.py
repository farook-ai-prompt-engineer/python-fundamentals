def information(role, *skills, **details):
    print(role)
    print(skills)
    print(details)


information(
    "DevOps Engineer", "Python", "Linux", "Docker", experience=2, location="Chennai"
)
