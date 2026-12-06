from Taxi import *
from User import *
from File import *

def save_users_to_file(user_db: File):
    lines = ["name,count_of_orders"]
    for u in sorted(users):
        lines.append(f"{u.name},{u.count_of_orders}")
    user_db.save_lines(lines)

def load_all_data():
    taxi_db = File("taxi.csv")
    cars_lines = taxi_db.get_lines()
    for i in range(1, len(cars_lines)):
        line = cars_lines[i].strip()
        if line:
            car = line.split(',')
            try:
                Taxi(car[0].strip(), car[1].strip(), car[2].strip(), car[3].strip())
            except ValueError as e:
                print(f"")

    user_db = File("user.csv")
    users_lines = user_db.get_lines()
    for i in range(1, len(users_lines)):
        line = users_lines[i].strip()
        if line:
            parts = line.split(',')
            name = parts[0].strip()
            count = int(parts[1].strip()) if len(parts) > 1 and parts[1].strip().isdigit() else 0
            User(name,count)
    return user_db

def register_user(user_db: File) -> User:
    name = input("Введите имя нового пользователя: ").strip()
    if not name:
        print("вы не написали имя.")
        return None
    new_user = User(name)
    save_users_to_file(user_db)
    print(f"Пользователь '{new_user.name}' (ID: {new_user.id}) зарегистрирован и сохранен в файл!")
    return new_user

def select_user() -> User:
    if not users:
        print("Сначала зарегистрируйтесь ")
        return None
    print("\n------Доступные пользователи -----")
    for u in sorted(users):
        print(u)
    try:
        uid = int(input("Введите ID пользователя:  "))
        user = get_user_by_id(uid)
        if user:
            print(f"вы вошли как: {user.name}")
            return user
        print("пользователь с таким ID не найден.")
    except ValueError:
        print("Введите числовой ID. ")
    return None


def make_order(user: User, user_db: File):
    if user.order is not None:
        print("У вас уже есть активный заказ!")
        return
    depart = input("Откуда: ")
    destination = input("Куда: ")
    try:
        user.create_order(depart, destination)
        save_users_to_file(user_db)
        print("\nЗаказ создан и счетчик сохранен в файл:")
        print(user.order)
    except ValueError as e:
        print(f"\n{e}")



if __name__ == '__main__':

    user_db = load_all_data()
    current_user = None


    while True:
        print(f"\n=======================")
        if current_user is None:
            print("текущий пользователь не выбран ")
            print("1. Регистрация (создать пользователя)")
            print("2. Выбрать пользователя")
            print("0. Выход")
        else:
            print(f"текущий пользователь : {current_user.name}(ID: {current_user.id})")
            print("1. Регистрация (создать пользователя)")
            print("2. Cменить пользователя")
            print("3. Сделать заказ")
            print("4. Посмотреть профиль")
            print("5. Завершить текущий заказ")
            print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            created = register_user(user_db)
            if created:
                current_user = created


        elif choice == "2":
            selected = select_user()
            if selected:
                current_user = selected

        elif choice == "0":
            print("Выход из программы ")
            break

        elif current_user is None:
            print("Сначала зарегистрируйтесь или выберите пользователя")

        elif choice == "3":
            make_order(current_user, user_db)

        elif choice == "4":
            print("\n========== профиль пользователя=======")
            print(current_user)
            if current_user.order:
                print(f"активный заказ: \n{current_user.order}")
            else:
                print("Активных заказов нет")


        elif choice == "5":
            if current_user.order:
                current_user.order.close()
                current_user.order = None
                print("\nЗаказ завершен, такси сново свободно")
            else:
                print("\nУ вас нет активного заказа")
        else:
            print("неверный ввод.")


