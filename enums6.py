from enum import Enum


class Environment(Enum):
    DEV = "dev"
    TEST = "test"
    PROD = "prod"


environment = Environment.PROD


match environment:

    case Environment.DEV:
        print("Development")

    case Environment.TEST:
        print("Testing")

    case Environment.PROD:
        print("Production")
