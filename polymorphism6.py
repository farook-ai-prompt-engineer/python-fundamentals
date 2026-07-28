class Bird:

    def fly(self):
        print("பறக்கிறது")


class Eagle(Bird):

    def fly(self):
        print("கழுகு உயரமாக பறக்கிறது")


bird = Eagle()

bird.fly()
