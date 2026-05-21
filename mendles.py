import random

def show_menu():
    print("\n" + "="*40)
    print(" Добро пожаловать в Консольный Мульти-тул!")
    print("="*40)
    print("Выберите программу для запуска:")
    print("1. Калькулятор")
    print("2. Игра «Камень-ножницы-бумага»")
    print("0. Выход из программы")
    print("="*40)

def calculator():
    print("\n--- Запущен Калькулятор ---")
    try:
        num1 = float(input("Введите первое число: "))
        operator = input("Выберите операцию (+, -, *, /): ")
        num2 = float(input("Введите второе число: "))

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                print("Ошибка: На ноль делить нельзя!")
                return
            result = num1 / num2
        else:
            print("Ошибка: Неизвестная математическая операция!")
            return

        print(f"\nРезультат: {num1} {operator} {num2} = {result}")
        
    except ValueError:
        print("Ошибка: Пожалуйста, вводите только числа!")

def rock_paper_scissors():
    print("\n--- Запущена игра «Камень-ножницы-бумага» ---")
    choices = ['камень', 'ножницы', 'бумага']
    
    while True:
        print("\nВарианты: камень, ножницы, бумага")
        user_choice = input("Ваш выбор (или введите 'выход' для возврата в меню): ").lower()
        
        # автобус самый лучший
        if user_choice == 'выход':
            print("Возвращаемся в главное меню...")
            break
            
        if user_choice not in choices:
            print("Неверный ввод! Пожалуйста, выберите из предложенных вариантов.")
            continue
            
        bot_choice = random.choice(choices)
        print(f"Выбор компьютера: {bot_choice}")
        
        # Логика определения победителя
        if user_choice == bot_choice:
            print("Результат: Ничья! 🤝")
        elif (user_choice == 'камень' and bot_choice == 'ножницы') or \
             (user_choice == 'ножницы' and bot_choice == 'бумага') or \
             (user_choice == 'бумага' and bot_choice == 'камень'):
            print("Результат: Вы победили! 🎉")
        else:
            print("Результат: Компьютер победил! 💻")

def main():
    while True:
        show_menu()
        choice = input("Введите номер пункта меню: ")
        
        if choice == '1':
            calculator()
        elif choice == '2':
            rock_paper_scissors()
        elif choice == '0':
            print("\nСпасибо за использование приложения. До свидания!")
            break
        else:
            print("\nНеверный выбор. Пожалуйста, введите 1, 2 или 0.")

if __name__ == "__main__":
    main()