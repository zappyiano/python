"""Suppose the original price was 100.

There is an 8% price increase.

The following formula would give us the new price:
original_price * 100% of the original + the new price increase = new_price
100 * 1.08 = 108"""""



tax_rate = 0.10

def final_price(price):
    return price * (1 + tax_rate)

if __name__ == "__main__":

    print (__name__)
    print ("Running pricing.py directly")
   
    while True: 
        try: 
            price = float(input("Input price: "))
            result = final_price(price)
            print(f"Final price with tax: {result:.2f}")
            break
        except ValueError as err:
            print("err:", err)
else: 
    print(__name__)