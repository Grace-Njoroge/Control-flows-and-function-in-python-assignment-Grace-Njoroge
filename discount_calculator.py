def calculator_discount(price, discount_percent):
    if discount_percent>=20:
        discount = price * (discount_percent / 100)
        final_price = price - discount
        return final_price
    else:
        return price
    
original_price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

final_price = calculator_discount(original_price, discount_percent)
if final_price < original_price:
        print(f"discount applied. The final price is: Ksh{final_price:.2f}")
else:
        print("No discount applied. The final price remains the same.")

    