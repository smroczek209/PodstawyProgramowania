import math

Amount = float(input("Enter an amount: "))

discount_percent = float(input("Enter discount in %: "))

reduction = Amount * (discount_percent / 100)
price_with_discount = Amount - reduction

print(f"Enter Price: {Amount}")
print(f"Enter discount: {discount_percent}%")
print(f"Reduction total: {round(reduction, 2)}")
print(f"Price with discount: {round(price_with_discount, 2)}")

