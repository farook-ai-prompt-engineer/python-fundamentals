day = input("இன்றைய நாள்: ")

match day:
    case "monday":
        print("இன்று திங்கள்.")

    case "tuesday":
        print("இன்று செவ்வாய்.")

    case "wednesday":
        print("இன்று புதன்.")

    case _:
        print("தெரியாத நாள்.")
