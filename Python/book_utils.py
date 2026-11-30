# 6. Modules
# - Create a separate module called book_utils.py.
# - Write a function to calculate a discount on the book price.
# - Import and use that function in your main program.

def discount(p,dis):
    discount_amt = p * dis /100
    final_p = p - discount_amt
    return final_p