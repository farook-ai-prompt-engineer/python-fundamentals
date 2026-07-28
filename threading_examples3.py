import threading
import time


def task():

    print("வேலை தொடங்கியது")

    time.sleep(2)

    print("வேலை முடிந்தது")


thread = threading.Thread(target=task)

thread.start()

thread.join()
