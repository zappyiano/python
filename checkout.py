import pricing

def main():
    price = 100
    result = pricing.final_price(price)
    print(f"Final price from checkout: {result:.2f}")

if __name__ == "__main__":    
    main()