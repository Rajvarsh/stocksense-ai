from inventory import calculate_stock_coverage,get_inventory_status



def main():
    products = [
        {"name": "Laptop", "stock": 100, "daily_sales": 10},
        {"name": "Mouse", "stock": 50, "daily_sales": 15},
        {"name": "Keyboard", "stock": 200, "daily_sales": 5}
    ]

    print("StockSense Ai - inventory Report ")

    for product in products:
        days = calculate_stock_coverage(
            product['stock'],
            product['daily_sales']
            )
        status =get_inventory_status(days)

        print(f"product name {product["name"]}")
        print(f"stock coverage {days:.2f} days")
        print(f"status: {status} ")
        print("-"*35)

        




if __name__ == "__main__":
    main()