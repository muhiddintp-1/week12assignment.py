def run_currency_exchange():
    rates =rates = {"EUR": 0.92, "GBP": 0.79, "JPY": 149.50, "CAD": 1.36, "AUD": 1.53}
    history = []
    print("===== Currency Exchange =====")
    while True:
        raw_string= input("Enter amount in USD (or 'q' to quit): ")
        if raw_string.lower() =='q':
            print("Goodbye!")
            break
        code = "?"
        try:
            amount = float(raw_string)
            if amount <= 0:
                raise ValueError("Amount must be greater than zero")
            code = input("Enter target currency code (EUR/GBP/JPY/CAD/AUD): ")
            if code.upper() not in rates:
                raise ValueError(f"Unknown currency code '{code}'")
            converted = amount * rates[code.upper()]
        except ValueError as e:
            print(f"ValueError: {e}")
            description_str = f"{raw_string} USD → {code}"
            history.append(("FAIL", description_str))
        else:
            print(f"{amount:.2f} USD = {converted:.2f} {code.upper()}")
            description_str = f"{amount:.2f} USD → {code.upper()}"
            history.append(("SUCCESS", description_str))
        finally:
            print("---")
    return history
run_currency_exchange()