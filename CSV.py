import csv

def students_list():
    filename = 'students.csv'
    while True:
        choice = input('Введите "r" для чтения, "w" для записи, "e" для завершения работы\n')
        if choice == 'r':
            min_age = int(input('Введите возраст студента'))
            min_score = int(input('Введите оценку'))
            with open(filename, 'r', encoding = 'UTF-8') as f:
                next(f)
                for line in f:
                    line = line.strip()
                    if line:
                        name, surname, age, score = line.strip().split(',')
                        if int(age) > min_age and float(score) > min_score:
                            print(f"{name} {surname} - {age} лет, общий балл: {score}")
        elif choice == 'w':
            name = input('Введите имя студента')
            surname = input('Введите фамилию студента')
            age = int(input('Введите возраст студента'))
            score = int(input('Введите оценку'))
            with open(filename, 'a', encoding = 'UTF-8') as f:
                f.write(f"{name},{surname},{age},{score}\n")
                print('Студент успешно добавлен')
        elif choice == 'e':
            break
students_list()
