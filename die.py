from random import randint

class Die():
    def __init__(self, sides = 6):
        self.sides = sides

    def roll_die(self):
        return randint(1, self.sides)


sixCube = Die()


for i in range(10):
    print(sixCube.roll_die())
