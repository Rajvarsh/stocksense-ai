from pathlib import Path

from data_loader import load_inventory
from inventory import calculate_stock_coverage
from inventory import get_inventory_status


def main():

    file_path = Path(__file__).parent / "data" / "inventory.csv"

    try:
        products = load_inventory(file_path)

    except OSError as error:
        print(f"Unable to load inventory: {error}")
        return

    print("StockSense AI - Inventory Report")
    print("=" * 40)

    for product in products:

        try:
            print(f"Product: {product['name']}")

            stock = float(product["stock"])
            daily_sales = float(product["daily_sales"])

            days = calculate_stock_coverage(stock, daily_sales)

            status = get_inventory_status(days)

            if days is None:
                print("Stock Coverage: Unavailable")
            else:
                print(f"Stock Coverage: {days:.2f} days")


            print(f"Status: {status}")

        except (TypeError, ValueError, KeyError) as error:
            print(f"Error: {error}")

        print("-" * 35)


if __name__ == "__main__":
    main()