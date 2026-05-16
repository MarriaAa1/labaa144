class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print (f"Название ресторана:{self.restaurant_name}, Тип кухни:{self.cuisine_type }")
class IceCreamStand(Restaurant):
     def __init__(self, restaurant_name, cuisine_type):
         super().__init__(restaurant_name, cuisine_type)
         self.location = location 
         self.working_house = working_house
         self.flavors = ["фисташковое","сырное","банановое","клубничное"]
         self.stick_icecream = []
         self.soft_icecream = []
     def show_flavors(self):
         print(f"Сорта мороженого: {self.flavors}")
     def add_flavors(self, flavors):
        self.flavors.append(flavors)
        print(f "{flavor} добавлен в список")
     def remove_flavors(self, flavors):
        if flavor in self.flavors.remove(fl
        print(f "{flavor} удален из списка")
     

    


        
    
Ice_Cream = IceCreamStand("Baskin Bobins","Кафе-мороженое")

Ice_Cream.describe_restaurant()
Ice_Cream.show_flavors()
