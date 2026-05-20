from random import choice

# Список всех возможных элементов
lotterylst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'a', 'b', 'c', 'd', 'e']

my_ticket = ['e', 10, 5, 'd']

attempts = 0
winning_ticket = []

while winning_ticket != my_ticket:
    winning_ticket = []
    for _ in range(4):
        winning_ticket.append(choice(lotterylst))
    attempts += 1

print(f"Выигрышная комбинация: {winning_ticket}")
print(f"Мой билет: {my_ticket}")
print(f"Потребовалось {attempts} попыток, чтобы выиграть!")