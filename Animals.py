class Animal():
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color
        self.hunger = 50 # уровень голода от 0 до 100
        self.energy = 80 # уровень энергии от 0 до 100

    def eat(self, food):
        self.hunger = max(0, self.hunger - 20)
        return f'{self.name} цвет: {self.color} ест {food}'

    def sleep(self):
        self.energy = min(100, self.energy + 30)
        return f'{self.name} спит. Энергия: {self.energy}%'

    def walk(self):
        self.energy = min(100,self.energy + 30)
        return f'{self.name} спит. Энергия: {self.energy}%'

    def walk(self):
        self.energy = max(0, self.energy - 10)
        return f'{self.name} гуляет. Энергия: {self.energy}%'

    def make_sound(self):
        return f'{self.name} издает звук'

    def get_info(self):
        return f'Имя: {self.name}, Возраст: {self.age} лет, Цвет: {self.color}, ' \
               f'Голод: {self.hunger}%, Энергия: {self.energy}%'

    def __str__(self):
        return f'{self.name} ({self.__class__.__name__}) - {self.age} лет, {self.color}'



class Monkey(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age, color)
        self.tail_height = 'длинный' # дополнительный атрибут

    def make_sound(self):
        return f'{self.name} издает крики: "У-у-у-а-а-а!"'

    def climb(self, tree_height):
        self.energy -= tree_height // 2
        return f'{self.name} залезает на дерево высотой {tree_height}м. ' \
               f'Осталось энергии: {max(0, self.energy)}%'

    def eat(self, food):

        if food.lower() == 'банан':
            self.hunger = max(0, self.hunger - 20)
            return f'{self.name} с удовольствием ест банан'
        return super().eat(food)


class Cow(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age, color)
        self.milk_produced = 0  # сколько молока дала за день

    def make_sound(self):
        return f'{self.name} мычит: "Му-у-у-у!" 🐄'

    def produce_milk(self):
        self.milk_produced += 5
        self.energy -= 10
        return f'{self.name} дает {self.milk_produced} литров молока сегодня'

    def eat(self, food):
        if food.lower() in ["трава", "сено"]:
            self.hunger = max(0, self.hunger - 25)
            return f'{self.name} жует траву 🐄'
        return super().eat(food)


class Pig(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age, color)
        self.muddy = False  # запачкана ли свинья

    def make_sound(self):
        return f'{self.name} хрюкает и верещит: "Хрю-хрю-хрю!" 🐷'

    def roll_in_mud(self):
        self.muddy = True
        return f'{self.name} валяется в грязи! Теперь она грязная'

    def clean(self):
        self.muddy = False
        return f'{self.name} чистая после купания 🧼'

    def eat(self, food):
        if food.lower() in ["овощи", "картошка"]:
            self.hunger = max(0, self.hunger - 25)
            return f'{self.name} с аппетитом хрупает {food}'
        return super().eat(food)


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age, color)
        self.whiskers_length = "длинные"
        self.mood = "спокойный"  # спокойный, игривый, сонный

    def make_sound(self):
        return f'{self.name} мяукает: "Мяу-мяу!" 🐱'

    def purr(self):
        return f'{self.name} мурлычет: "Мр-р-р-р..." 😸'

    def hunt(self):
        self.energy -= 15
        self.mood = "игривый"
        return f'{self.name} охотится за мышкой!'

    def eat(self, food):
        if food.lower() in ["рыба", "мясо"]:
            self.hunger = max(0, self.hunger - 30)
            return f'{self.name} ест {food} с удовольствием'
        return f'{self.name} нюхает {food} и отворачивается'


# ДЕМОНСТРАЦИЯ РАБОТЫ

def farm_demo():
    # Создаем животных
    monkey = Monkey("Чи-чи", 5, "коричневый")
    cow = Cow("Бурёнка", 4, "черно-белая")
    pig = Pig("Хрюша", 2, "розовый")
    cat = Cat("Мурзик", 3, "рыжий")

    animals = [monkey, cow, pig, cat]

    print("=== ИНФОРМАЦИЯ О ЖИВОТНЫХ ===\n")

    for animal in animals:
        print(animal.get_info())
        print(animal.make_sound())
        print(animal.eat(
            "банан" if isinstance(animal, Monkey) else "трава" if isinstance(animal, Cow) else "овощи" if isinstance(
                animal, Pig) else "рыба"))
        print("---")

    print("\n=== СПЕЦИАЛЬНЫЕ МЕТОДЫ ===\n")

    print(monkey.climb(5))
    print(cow.produce_milk())
    print(pig.roll_in_mud())
    print(cat.hunt())
    print(cat.purr())

    print("\n=== СОСТОЯНИЕ ПОСЛЕ ДЕЙСТВИЙ ===\n")
    for animal in animals:
        print(animal.get_info())


if __name__ == "__main__":
    farm_demo()




