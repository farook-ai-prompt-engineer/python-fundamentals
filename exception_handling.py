try:
    file = open("data.txt")

except FileNotFoundError:
    print("File கிடைக்கவில்லை.")
