class Restaurant:
    """Простая модель ресторана."""

    def __init__(self, restaurant_name, cuisine_type):
        """Инициализация атрибутов ресторана."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """Выводит информацию о ресторане."""
        return (f"Название ресторана: {self.restaurant_name}")
        return (f"Тип кухни: {self.cuisine_type}")

    def open_restaurant(self):
        """Сообщает, что ресторан открыт."""
        return (f"Ресторан {self.restaurant_name} открыт!")

class IceCreamStand(Restaurant):
    def __init__(self,restaurant_name, cuisine_type, flavours: list):
        super().__init__(restaurant_name, cuisine_type)
        self.flavours = flavours

    def describe_flavours(self):
        for flavour in self.flavours:
            print(f'We have flavor: {flavour}!')

if __name__ == '__main__':
    koreanIceCreamStand = IceCreamStand('Korea','Korean', ['banana','cherry','choko', 'apple'])
    koreanIceCreamStand.open_restaurant()
    koreanIceCreamStand.describe_flavours()