system_commands = ["off", "report"]
currency = {"quarters": 0.25, "dimes": 0.10, "nickles": 0.05, "pennies": 0.01}

MENU = {
    "espresso": {"ingredients": {"water": 50, "coffee": 18,}, "cost": 1.5,},
    "latte": {"ingredients": { "water": 200, "milk": 150, "coffee": 24,}, "cost": 2.5,},
    "cappuccino": {"ingredients": {  "water": 250, "milk": 100, "coffee": 24,}, "cost": 3.0,}
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

profit = 0


def check_resources(order_ingredients):
  for item in order_ingredients:
    if order_ingredients[item] > resources[item]:
      print(f"Sorry there is not enough {item} to make your {customer_input}.")
      return False
  return True


def process_coins():
  print("\nPlease insert coins.")
        
  customer_quarters = int(input("\nHow many quarters are you inserting?\n"))
  quarter_total = customer_quarters*currency["quarters"]

  customer_dimes = int(input("\nHow many dimes are you inserting?\n"))
  dimes_total = customer_dimes*currency["dimes"]

  customer_nickles = int(input("\nHow many nickles are you inserting?\n"))
  nickles_total = customer_nickles*currency["nickles"]

  customer_pennies = int(input("\nHow many pennies are you inserting?\n"))
  pennies_total = customer_pennies*currency["pennies"]

  total_customer_money = quarter_total + dimes_total + nickles_total + pennies_total
  print(f"Price inserted: {total_customer_money}") # for testing purposes only
  
  return total_customer_money


def is_transaction_succesful(money_received, drink_cost):
  global profit
  change = 0

  if money_received < drink_cost:
    print("Sorry that's not enough money. Money refunded.")
    return False
  else:
    change = round(money_received - drink_cost, 2)
    if change > 0:
      print(f"Here is ${change} in change.")

    profit+=drink_cost
    print(profit) # For testing purposes only
  return True # Placeholder


def make_cofee(product, order_ingredients)


while True:
    customer_input = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if customer_input == "off":
      break
    elif customer_input == "123456":
      print("Entering maintenance mode...")
    elif customer_input not in MENU:
      print("Invalid input. Please try again.")
      continue
    else:
      order_validation = check_resources(MENU[customer_input]["ingredients"])

      if order_validation:
        inserted_money = process_coins()
        is_transaction_succesful(inserted_money, MENU[customer_input]["cost"])
        make_cofee(customer_input, MENU[customer_input]["ingredients"])
      else:
        print("False")
        break
