#calculations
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

#list methods
def appy_prices(prices, percent):
    discounted_price = []
    for p in prices:
        cal_discount = calculate_discount(p, percent)
        cal_discount_price = calculate_discount_price(p, cal_discount)
        discounted_price.append(cal_discount_price)
    return discounted_price

price_list = [20000, 30000, 40000]
print(appy_prices(price_list, 20))