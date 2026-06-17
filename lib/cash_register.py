#!/usr/bin/env python3

class CashRegister:
    """
    A cash register object that simulates basic e-commerce checkout functionality.
    Supports adding items, applying discounts, and voiding transactions.
    """

    def __init__(self, discount=0):
        """
        Initialize the cash register with optional discount.
        
        Args:
            discount (int): Optional discount percentage (0-100). Defaults to 0.
        """
        # Validate discount is an integer between 0-100
        if not isinstance(discount, int) or discount < 0 or discount > 100:
            print("Not valid discount")
            self.discount = 0
        else:
            self.discount = discount
        
        # Initialize total price to 0
        self.total = 0
        
        # Initialize items list (stores item names, including duplicates for quantity)
        self.items = []
        
        # Initialize previous_transactions to track all transactions for potential voiding
        self.previous_transactions = []

    def add_item(self, item, price, quantity=1):
        """
        Add an item to the cash register.
        
        Args:
            item (str): Name of the item to add
            price (float): Price per unit of the item
            quantity (int): Number of units to add (defaults to 1)
        """
        # Calculate total price for this transaction
        transaction_total = price * quantity
        
        # Add price to total
        self.total += transaction_total
        
        # Add item to items list (repeated by quantity)
        for _ in range(quantity):
            self.items.append(item)
        
        # Record transaction for potential voiding
        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity,
            "total": transaction_total
        }
        self.previous_transactions.append(transaction)

    def apply_discount(self):
        """
        Apply the discount to the total price.
        Prints a success message with the new total, or error if no discount.
        """
        # Check if there is a discount to apply
        if self.discount == 0:
            print("There is no discount to apply.")
        else:
            # Calculate discount amount and subtract from total
            discount_amount = self.total * (self.discount / 100)
            self.total = self.total - discount_amount
            
            # Format total without unnecessary decimal places
            formatted_total = f"{self.total:g}"
            print(f"After the discount, the total comes to ${formatted_total}.")

    def void_last_transaction(self):
        """
        Remove the last transaction from the register.
        Subtracts the transaction amount from total and removes items from items list.
        """
        # Get the last transaction
        if self.previous_transactions:
            last_transaction = self.previous_transactions.pop()
            
            # Subtract transaction amount from total
            self.total -= last_transaction["total"]
            
            # Remove items from items list (remove by quantity)
            for _ in range(last_transaction["quantity"]):
                if self.items and self.items[-1] == last_transaction["item"]:
                    self.items.pop()
