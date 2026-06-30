# Создаем 100 котов (без шляп)
cats = [f"Кот_{i+1}" for i in range(100)]
hats = [False] * 100  # False = без шляпы

# Проходим по кругам от 1 до 100
for circle in range(1, 101):
    print(f"\nКруг {circle}:")
    for i in range(len(cats)):
        # Проверяем, должен ли кот получить шляпу на этом круге
        if (i + 1) % circle == 0:
            hats[i] = not hats[i]  # переключаем состояние
            action = "надели" if hats[i] else "сняли"
            print(f"  {action} шляпу с {cats[i]}")

# Подсчет котов со шляпами
cats_with_hats = sum(hats)
print(f"\nВсего котов со шляпами: {cats_with_hats}")

# Показываем первых 20 котов
print("\nПервые 20 котов:")
for i in range(20):
    status = "🎩" if hats[i] else "😺"
    print(f"{cats[i]}: {status}")