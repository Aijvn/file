while True:
    print ("Простой канкулятор.")
    operasion = input('Выберите операцию(1/2/3/4/5):')
    num1 = int(input('Введите первое число: '))
    num2 = int(input('Введите второе число: '))
    if operasion == "1":
        num1 += num2
        print(num1)

    elif operasion == "2":
        num1 -= num2
        print (num1)

    elif operasion == "3":
        num1 *= num2
        print(num1)

    elif operasion == "4":
        num1 %= num2
        print(num1)
    elif operasion == "5":
        print('Стоп')
    else:
        print('Ошибка!')