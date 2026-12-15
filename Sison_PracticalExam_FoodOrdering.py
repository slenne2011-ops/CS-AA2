from abc import ABC, abstractmethod

class Payment(ABC):
  def __init__ (self, customer_name,food_item,quantity,unit_price):
    self.__customer_name = customer_name
    self.__food_item = food_item
    self.__quantity = quantity
    self.__unit_price = unit_price

  def get_customer_name(self):
    return self.__customer_name

  def get_food_item(self):
    return self.__food_item

  def get_quantity(self):
    return self.__quantity

  def get_unit_price(self):
    return self.__unit_price

  def get_total_amount(self):
    return self.__quantity * self.__unit_price

  def display_order(self):
    print("\n----- ORDER SUMMARY -----")
    print(f"ECustomer Name: {self.__customer_name}")
    print(f"Food item: {self.__food_item}")
    print(f"Quantity: {self.__quantity}")
    print(f"Total Amount: {self.get_total_amount()}")

  @abstractmethod
  def process_payment(self):
    pass

class CashPayment(Payment):
  def __init__ (self, customer_name,food_item,quantity,unit_price,cash_recieved):
    super().__init__(customer_name,food_item,quantity,unit_price)
    self.cash_recieved = cash_recieved

  def process_payment(self):
    total = self.get_total_amount()
    if self.cash_recieved >= total:
      change = self.cash_recieved - total
      print(f"""
Payment Method: Cash
Cash Recieved: PHP {self.cash_recieved}
Change: PHP {change}
Cash payement successful!""")
    else:
      print("Not enough cash recieved. Payment failed.")

class GCashPayment(Payment):
  def __init__ (self, customer_name,food_item,quantity,unit_price,reference_number):
    super().__init__(customer_name,food_item,quantity,unit_price)
    self.__reference_number = reference_number

  def process_payment(self):
    print(f"Payment Method: GCash")
    print(f"Reference Number: {self.__reference_number}")
    print(f"Amount Paid: PHP {self.get_total_amount()}")
    print(f"Gcash payment successful!")

class CardPayment(Payment):
  def __init__ (self, customer_name,food_item,quantity,unit_price,card_type):
    super().__init__(customer_name,food_item,quantity,unit_price)
    self.__card_type = card_type

  def process_payment(self):
    print(f"Payment Method: Card")
    print(f"Amount Paid: PHP {self.get_total_amount()}")
    print(f"Card payment successful!")

def get_order():
  customer_name = input("Enter customer name: ")
  food = input("Select food item(1-3): ")
  quantity = int(input("Enter quantity: "))

  while food not in ["1", "2","3"]:
    print("Invalid food selection. Please Try again.")
    food = input("Select food item(1-3): ")
  else:
    if food == "1":
      food_item = "Chicken Burger"
      unit_price = 120.0
    elif food == "2":
      food_item = "Pepperoni Pizza"
      unit_price = 250.0
    else:
      food_item = "Carbonara"
      unit_price = 180.0

    total_amount = quantity * unit_price
    print(f"Total Amount: PHP {total_amount}")
    return customer_name, food_item, quantity, unit_price

print("=========================================")
print("    FOOD ORDERING AND PAYMENT SYSTEM     ")
print("=========================================")

print("\n==========FOOD MENU =============")
print("""
1. Chicken Burger - PHP 120.0
2. Pepperoni Pizza - PHP 250
3. Carbonara - PHP 180""")
print("===================================")

print("\n--- CASH ORDER ---")
name, item, num, price = get_order()
total = num*price
cash = float(input("Enter cash received: "))
while cash < total:
  print("\nCash is short. Try again")
  cash = float(input("\nEnter cash received: "))

cash_order = CashPayment(name,item,num,price,cash)

print("\n--- GCash ORDER ---")
name, item, num, price = get_order()
ref_num = input("Enter GCash reference number: ")
gcash_order = GCashPayment(name,item,num,price,ref_num)

print("\n--- Card ORDER ---")
name, item, num, price = get_order()
card = input("Enter Card type: (Visa/Mastercard): ")
while card not in ["Visa", "Mastercard", "visa", "mastercard"]:
  print("\nInvalid card. Try Again")
  card = input("\nEnter Card type: (Visa/Mastercard): ")
card_order = CardPayment(name,item,num,price,card)

orders = [cash_order, gcash_order, card_order]

print("\n==================================")
print("      RECEIPT / TRANSACTIONS        ")
print("====================================")
for a in orders:
  a.display_order()
  a.process_payment()


print("\n====================================")
print("        END OF PROGRAM                ")
print("===================================")
