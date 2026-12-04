import random

secret_number = random.randint(1, 100)

play_game = "да"

while play_game == "да":

    secret_number = random.randint(1, 100)

    attempts = 0

    guessed = False

    print("-------- ИГРА УГАДАЙ ЧИСЛО --------")
    print("1 - Уровень сложности лёгкий")
    print("2 - Уровень сложности средний")
    print("3 - Уровень сложности сложный")
    print("-----------------------------------")

    difficulty = int(input("Выберите уровень сложности:"))

    if difficulty == 1:
         max_attempts = 12

    elif difficulty == 2:
         max_attempts = 8

    elif difficulty == 3:
         max_attempts = 5

    else:
        print("Неверный выбор! Выбрана средняя сложность.")
        max_attempts = 8
        
    print("\nЯ загадал число от 1 до 100")
    print("У тебя есть:", max_attempts, "Попыток")

    while attempts < max_attempts and guessed == False:
         option_number = int(input("\nВведите число:"))
         attempts += 1

         if option_number < secret_number:
             print("Загадоное число больше")

         elif option_number > secret_number:
             print("Загадоное число меньше :")

         else:
             print("\nВы угадали!")
             guessed = True

    if guessed == True:
        print("\nПоздравляю, вы победили!")
        print("Количество ваших попыток:", attempts)
          
    else:
        print("\nПопытки закончились!")
        print("Загаданное число было:", secret_number)

    play_game = input("\nХочешь сыграть ещё раз? (да/нет): ")

print("\nСпасибо за игру!")
