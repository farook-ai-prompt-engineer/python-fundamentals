import threading


def task_one():
    print("Task 1")


def task_two():
    print("Task 2")


thread1 = threading.Thread(target=task_one)
thread2 = threading.Thread(target=task_two)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("முடிந்தது.")
