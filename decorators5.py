def logger(function):

    def wrapper(*args, **kwargs):

        print(f"{function.__name__} ஆரம்பம்")

        result = function(*args, **kwargs)

        print(f"{function.__name__} முடிவு")

        return result

    return wrapper


@logger
def deploy():

    print("Deployment நடக்கிறது")


deploy()
