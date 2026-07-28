numbers = [10, 20]

iterator = iter(numbers)

while True:
    try:
        print(next(iterator))
    except StopIteration:
        print("அனைத்து மதிப்புகளும் முடிந்துவிட்டன.")
        break
