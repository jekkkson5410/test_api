from SFMshop.src.models.exceptions import ValidationError


class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f'Товар: {self.name},Цена: {self.price}руб.,Количество: {self.quantity}'

    def get_total_price(self):
        return self.price*self.quantity

    def __repr__(self):
        return f"Product('{self.name}'{self.price},{self.quantity})"

    def set_price(self,price):
        if price<0:
            raise ValidationError("Цена не может быть отрицательной")
        self.price=price
    def get_total_prices(self):
        return self.price*self.quantity

    # def check_stock(self):
    #     return self.quantity
    #
    # def update_stock(self,amount):
    #     if amount<0:
    #         raise ValidationError("Количество не может быть отрицательным")
    #     self.quantity=amount



    # def apply_discount(self,discount_persent):
    #     if discount_persent>100 and discount_persent<0:
    #         raise ValidationError('Скидка должны быть от 0 до 100')
    #     self.price-=self.price*(discount_persent/100)
    #     return self.price
    # def calculate_shipping(self):
    #     pass
    # def get_categoriess(self):
    #     pass
    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return self.name == other.name and self.price == other.price



    def __lt__(self,other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price


