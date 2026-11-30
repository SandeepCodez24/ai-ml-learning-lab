def calculate_discount(price, percentage):
  if (price <= 0):
    print("Invalid: Price")
    return None
  if not (0 <= percentage <= 100):
      print("Invalid: Discount range")
      return 0
  elif (price > 0):
    discount = (price * percentage) / 100
    return int(discount)
  else:
    return None

def calculate_discount_price(price, discount):
  if (price <= 0):
    print("Invalid: Price")
    return None
  elif (discount == 0):
    print("Invalid: Discount")
    return 0
  else:
    discount_price = price - discount
    return int(discount_price)
      

def calculate_tax(price, tax_rate):
  if (price <= 0):
    print("Invalid: Price")
    return None
  elif not (0 <= tax_rate <= 100):
      print("Invalid: Tax range")
      return None
  else:
    tax = (price * tax_rate) / 100
    return tax


def calculate_final_price(price, discount, tax_rate):
  if (price <= 0):
    print("Invalid: Price")
    return None
  elif not (0<= discount <=100):
      print("Invalid: Discount range")
      return None
  elif not (0<= tax_rate <=100):
      print("Invalid: Tax range")
      return None
  elif (price > 0):
    discount_price = calculate_discount(price, discount)
    discounted_price = calculate_discount_price(price, discount_price)
    tax_amount = calculate_tax(discounted_price, tax_rate)
    final_price = discounted_price + tax_amount
    return int(final_price)
  else:
    return None


def display_invoice(price, discount, tax, final_price):
  print("Original Price: ", price)
  print("Discount: ", discount)
  print("Tax: ", tax)
  print("Final Price: ", final_price)


original_price = 500
discount = 850
tax_rate = 18
discount_price = calculate_discount(original_price,discount)
discounted_price = calculate_discount_price(original_price, discount_price)
tax_price = calculate_tax(discounted_price, tax_rate)
print("Original_Price: ", original_price)
print("discount: ", discount_price)
print("Discounted Price: ", discounted_price)
print("Tax: ", tax_price)
print("final_price: ", calculate_final_price(original_price, discount, tax_rate))