from multiprocessing import Process


def hello():

    print("வணக்கம் நண்பா!")


if __name__ == "__main__":

    process = Process(target=hello)

    process.start()

    process.join()

    print("Program முடிந்தது.")
