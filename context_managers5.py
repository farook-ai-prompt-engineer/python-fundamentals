class MyContext:

    def __enter__(self):
        print("உள்ளே வந்தோம்")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("வெளியே சென்றோம்")


with MyContext():
    print("வேலை நடக்கிறது")
