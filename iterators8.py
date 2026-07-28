numbers = [100, 200]

iterator = iter(numbers)

try:
    while True:
        print(next(iterator))
except StopIteration:
    print("முடிந்தது")
