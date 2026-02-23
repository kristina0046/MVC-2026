from shoe import Shoe

class ShoeController:
    def __init__(self,model,view):
        self.model = model
        self.view = view

    def add_shoe(self, id, gender_type, type, color, price,brand, size):
        shoe = Shoe(id,gender_type,type,color,price,brand,size)
        success =  self.model.add_shoe(shoe)

        if success:
            self.view.show_message(f"shoe with ID {id} was added")
        else:
            self.view.show_message(f"Shoe with ID {id} was not added")

    def remove_shoe(self, id):
        success = self.model.remove_shoe(id)
        if success:
            self.view.show_message(f"shoe with ID {id} was removed")
        else:
            self.view.show_message(f"Shoe with ID does not exist")


    def show_all_shoes(self):
        shoes = self.model.get_all_shoes()
        self.view.shoe_list(shoes)

    def show_shoes_by_size(self,size):
        shoes = self.model.get_shoes_by_size(size)
        self.view.shoe_list(shoes)

    def get_total_price(self):
        total= self.model.get_total_price()
        self.view.show_total_price(total)
