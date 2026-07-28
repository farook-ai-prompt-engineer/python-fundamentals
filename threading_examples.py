import threading


def say_hello():
    print("வணக்கம் நண்பா!")


thread = threading.Thread(target=say_hello)

thread.start()

thread.join()

print("Program முடிந்தது.")
