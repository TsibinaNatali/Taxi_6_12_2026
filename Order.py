import random
from Taxi import *

class Order:
    id = 0

    def __init__(self,depart,destination,user_id,price=None):
        free_taxi = get_free_taxi()
        if free_taxi is None:
            raise ValueError("Свободных нет")

        self.id = Order.id
        Order.id += 1

        self.depart = depart
        self.destination = destination
        self.user_id = user_id
        self.taxi = free_taxi
        self.taxi.status = True
        self.taxi_number = free_taxi.num
        self.price = price if price is not None else random.randint(200,1000)



    def close(self):
        self.taxi.status = False


    def __str__(self):
        return (
            f"Заказ #{self.id} | user: {self.user_id} | от: {self.depart}"
            f" куда: {self.destination} | цена: {self.price} руб.\nназначен:"
            f" {self.taxi}"
        )




if __name__ == '__main__':
    try:
        car1 = Taxi("a678po", "Alex", "red", "Opel")
        car3 = Taxi("a678oo", "Pol", "red", "Opel")
        car4 = Taxi("a678om", "Pol", "red", "Opel")
        order1 = Order("t1", "t2", "1")
        order2 = Order("t1", "t2", "2")
        order3 = Order("t1", "t2", "3")
        order4 = Order("t1", "t2", "4")
    except ValueError as er:
        print(er)
    except AttributeError as er:
        print("нет свободных машин")

    show_all_free_taxi()
