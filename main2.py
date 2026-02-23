from shoeController import ShoeController
from shoeModel import ShoeModel
from shoeView import ShoeView

model = ShoeModel()
view = ShoeView()
controller = ShoeController(model, view)

controller.add_shoe(1, "men", "sneakers", "black", 80, "Nike", 42)
controller.add_shoe(2, "women", "heels", "red", 120, "Zara", 38)
controller.add_shoe(3, "men", "boots", "brown", 150, "Timberland", 43)
controller.add_shoe(4, "women", "sandals", "white", 50, "Adidas", 39)
controller.add_shoe(5, "men", "running", "blue", 95, "Puma", 44)
controller.add_shoe(6, "women", "sneakers", "pink", 85, "Nike", 37)
controller.add_shoe(7, "men", "formal", "black", 130, "Ecco", 42)
controller.add_shoe(8, "women", "boots", "black", 140, "Guess", 40)
controller.add_shoe(9, "men", "sandals", "gray", 60, "Reebok", 41)
controller.add_shoe(10, "women", "running", "purple", 90, "Asics", 38)

print("\n-----VSETKY TOPANKY-----")
controller.show_all_shoes()

print("\n-----TOPANKY VELKOST 42-----")
controller.show_shoes_by_size(42)

print("\n-----CELKOVA CENA-----")
controller.get_total_price()

print("\n----ODSTRANENIE ID 3----")
controller.remove_shoe(3)

print("\n----VSETKY TOPANKY PO ODSTRANENI----")
controller.show_all_shoes()

