from multiprocessing import Process


def greet(name):

    print(f"வணக்கம் {name}")


if __name__ == "__main__":

    process = Process(target=greet, args=("Farook",))

    process.start()

    process.join()
