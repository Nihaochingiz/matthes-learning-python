class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return f'Площадь прямоугольника {self.length * self.width}'

class Square(Rectangle):
    def __init__(self, side_length):
        super().__init__(side_length, side_length)

newSquare = Square(4)
newSquare.width = 5
print(newSquare.area())