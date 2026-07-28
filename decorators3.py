def decorator(function):

    def wrapper(name):

        print("ஆரம்பம்")

        function(name)

        print("முடிவு")

    return wrapper


@decorator
def welcome(name):

    print(f"வணக்கம் {name}")


welcome("Farook")
