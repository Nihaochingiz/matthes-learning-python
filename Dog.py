class Dog:
    species = 'Canis familiaris'

    def __init__(self, name, age, coat_color):
        self.name = name
        self.age = age
        self.coat_color = coat_color

    def description(self):
        return f'{self.name}, {self.age} years old'

    def speak(self, sound):
        return f'{self.name}, says {sound}'


philo = Dog('Philo', 5, 'black')

print(f'{philo.name}`s coat is {philo.coat_color}')