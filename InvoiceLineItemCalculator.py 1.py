# Ratikia Catlett
# CIS261 -Invoice Line-Item Calculator 
# Date: 8/13/25
 
def get_price():
    """ Get and validtae a non-negative price (float)."""
    
    while True:
        try:
            value = float(input("Enter price:")) 
            if value < 0:
                print("Price must be 0 or more. Try again.") 
                continue
            return value
        except ValueError:
            print("Invalid price. Use numbers only (e.g., 12.99)")
def get_quantity():
    """Get and validate a positive quantity (int)."""
    
    while True:
        try:
            qty = int(input("Enter quantity:"))
            if qty <= 0: 
                print("Quantity must be 1 or more. Try again")
                continue
            return qty
        except ValueError:
            print("Invalid quantity. Enter a whole number (e.g.,2)")
def main():
    print("The Invoice Line Item Calculator\n")
    
    while True:
         price = get_price()
         qty = get_quantity()
         total = price * qty
         
         print(f"\nPrice: ${price:,.2f}")
         print(f"Quantity: {qty}")
         print(f"Total: ${total:,.2f}\n")
         
         again = input("Enter another line item? (y/n):").strip().lower()
         if again.lower() != "y":
            print("\nBye!")
            break
                
    if __name__ == "__main__":
        main()
                                  