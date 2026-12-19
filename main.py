
from inventory import calculate_stock_coverage
from inventory import get_inventory_status


def main():

    products = [
        {"name": "Laptop", "stock": 110, "daily_sales": 10},
        {"name": "Mouse", "stock": 50, "daily_sales": 0},
        {"name": "Keyboard", "stock": -20, "daily_sales": 5},
        {"name": "Monitor", "stock": "abc", "daily_sales": 10},
        {"name": "Printer", "stock": None, "daily_sales": 5}
    ]
    print("StockSense AI - Inventory Report")
    for product in products:

        print(f"Product: {product['name']}")

        try:
            days = calculate_stock_coverage(
                product["stock"],
                product["daily_sales"]
            )

            status = get_inventory_status(days)

            if days is None:
                print("Stock Coverage: Unavailable")
            else:
                print(f"Stock Coverage: {days:.2f} days")

            print(f"Status: {status}")

        except (TypeError, ValueError) as error:
            print(f"Error: {error}")

        print("-" * 35)


if __name__ == "__main__":
    main()

