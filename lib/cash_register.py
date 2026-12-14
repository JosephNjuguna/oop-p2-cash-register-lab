#!/usr/bin/env python3


class CashRegister:
    def __init__(self, discount: int = 0) -> None:
        self._discount = 0
        self.total = 0
        self.items = []
        self.previous_transactions = []
        self.discount = discount

    @property
    def discount(self) -> int:
        return self._discount

    @discount.setter
    def discount(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            print("Not valid discount")
            return
        if value < 0 or value > 100:
            print("Not valid discount")
            return
        self._discount = value

    def add_item(self, item: str, price: float, quantity: int = 1) -> None:
        self.items.extend([item] * quantity)
        self.total += price * quantity
        self.previous_transactions.append(
            {
                "item": item,
                "price": price,
                "quantity": quantity,
            }
        )

    def apply_discount(self):
        if not self.discount or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        last_tx = self.previous_transactions.pop()
        for _ in range(last_tx["quantity"]):
            if last_tx["item"] in self.items:
                self.items.remove(last_tx["item"])

        discounted_total = self.total * ((100 - self.discount) / 100)
        self.total = int(discounted_total) if float(discounted_total).is_integer() else round(discounted_total, 2)

        print(f"After the discount, the total comes to ${self.total}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_tx = self.previous_transactions.pop()
        for _ in range(last_tx["quantity"]):
            if last_tx["item"] in self.items:
                self.items.remove(last_tx["item"])

        line_cost = last_tx["price"] * last_tx["quantity"]
        updated = max(0, self.total - line_cost)
        self.total = int(updated) if float(updated).is_integer() else round(updated, 2)