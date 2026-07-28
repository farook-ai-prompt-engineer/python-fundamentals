import threading
import time


def work():

    time.sleep(2)

    print("வேலை முடிந்தது")


thread = threading.Thread(target=work)

thread.start()

thread.join()

print("Program முடிந்தது.")
