def decorator(function):

    def wrapper():

        print("Function ஆரம்பம்")

        function()

        print("Function முடிவு")

    return wrapper


def welcome():

    print("வணக்கம் நண்பா!")


welcome = decorator(welcome)

welcome()
