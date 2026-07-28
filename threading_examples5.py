import threading
import time


def monitor_server(name):

    print(f"{name} கண்காணிக்கப்படுகிறது...")

    time.sleep(2)

    print(f"{name} சரியாக இயங்குகிறது.")


servers = ["Web Server", "Database Server", "Cache Server"]

threads = []

for server in servers:

    thread = threading.Thread(target=monitor_server, args=(server,))

    thread.start()

    threads.append(thread)

for thread in threads:
    thread.join()

print("அனைத்து Server-களும் சரிபார்க்கப்பட்டன.")
