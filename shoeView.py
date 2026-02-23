class ShoeView:
    def __init__(self):
        pass
    def show_message(self, message):
        print(message)

    def show_shoe(self, shoe):
        print(f"ID: {shoe.id}")
        print(f"Značka: {shoe.brand}")
        print(f"Typ: {shoe.type}")
        print(f"Farba: {shoe.color}")
        print(f"Veľkosť: {shoe.size}")
        print(f"Cena: {shoe.price}€")

    def shoe_list(self,shoes):
        if not shoes:
            print("No shoes")
            return
        for shoe in shoes:
            self.show_shoe(shoe)

    def show_total_price(self, total):
        print(f"Total price: {total}")

