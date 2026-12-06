cars = set()

def validate_num(num:str):
    num = num.lower()
    valid_alpha = 'etopakxcbm'
    if len(num) != 6:
        return False
    if num[0] not in valid_alpha or num[4] not in valid_alpha or num[5] not in valid_alpha:
        return False
    return num[1].isdigit() and num[2].isdigit() and num[3].isdigit()



# поиск свободного такси
def get_free_taxi():
    for car in cars:
        if not car.status:
            return car
    return None



# вывод всех свободных такси
def show_all_free_taxi():
    for car in cars:
        if not car.status:
            print(car)

class Taxi:
    nums = set()

    def __init__(self,num,driver,color,model):
        if not validate_num(num):
            raise ValueError("Невалидный гос. номер")
        if num in Taxi.nums:
            raise ValueError(f"Номер {num} уже существует")

        self.num = num
        self.driver = driver
        self.color = color
        self.model = model
        self.status = False

        Taxi.nums.add(num.lower())
        cars.add(self)

    def set_status(self, status: bool):
        self.status = status

    def __str__(self):
        state = "Занята" if self.status else "Свободна"
        return f"[{self.num}] - {self.color} - {self.model} - (водитель, {self.driver}) - {state}"