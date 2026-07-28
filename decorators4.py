def decorator(function):

    def wrapper(*args, **kwargs):

        print("Before")

        result = function(*args, **kwargs)

        print("After")

        return result

    return wrapper


@decorator
def add(a, b):

    return a + b


print(add(10, 20))
