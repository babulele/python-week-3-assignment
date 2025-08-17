def calculate_discount(price, discount_percentage):
   if discount_percentage >= 20:
    return price - (price * discount_percentage / 100)
   else:
    return price 

#asks users to input price and discount percentage
price = int(input("Enter the price: "))
discount_percentage = int(input("Enter the discount percentage: "))
final_price = calculate_discount(price, discount_percentage)

#prints the final price after applying the discount
print(final_price)

