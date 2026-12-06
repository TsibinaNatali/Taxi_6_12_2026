from Taxi import *
from User import *
from File import *

def make_order(user: User):
    if user.order is not None:
        print("У вас уже есть активный заказ!")
        return


    depart = input("Откуда: ")
    destination = input("Куда: ")
    try:
        user.create_order(depart, destination)
        print("\nЗаказ создан:")
        print(user.order)
    except ValueError as e:
        print(f"\n{e}")



if __name__ == '__main__':
    taxi_db = File("taxi.csv")
    cars_lines = taxi_db.get_lines()
    for i in range(1, len(cars_lines)):
        car = cars_lines[i].strip().split(',')
        Taxi(car[0], car[1], car[2], car[3])

    user_db = File("user.csv")
    users_lines = user_db.get_lines()
    for i in range(1, len(users_lines)):
        data = users_lines[i].strip().split(',')
        if len(data) == 2:
            User(data[0], data[1])
        else:
            User(data[0])

    current_user = get_first_user()
    if current_user is None:
        print("Ошибка: в файле user.csv нет пользователей!")
        exit()


    while True:
        print(f"\n--- МЕНЮ ({current_user.name}) ---")
        print("1. Сделать заказ")
        print("2. Посмотреть профиль")
        print("3. Завершить заказ")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            make_order(current_user)
        elif choice == "2":
            print("\n--- Профиль ---")
            print(current_user)
            if current_user.order:
                print(current_user.order)
        elif choice == "3":
            if current_user.order:
                current_user.order.close()
                print("\nЗаказ завершен, машина свободна.")
            else:
                print("\nАктивного заказа нет.")
        elif choice == "0":
            lines_to_save = ["name,orders"]
            for user in users:
                lines_to_save.append(f"{user.name},{user.count_of_orders}")

            user_db.save_lines(lines_to_save)
            print("Данные пользователей сохранены.")
            break
        else:
            print("Неверный ввод.")