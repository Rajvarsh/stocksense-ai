def validate_inventory(stock,daily_sales):
    if not isinstance(stock,(int,float)) or isinstance(stock,bool):
        raise TypeError("stock must be a number")
    if not isinstance(daily_sales,(int,float)) or isinstance(daily_sales,bool):
        raise TypeError("Daily Sales must be a number")


    if stock<0:
        raise ValueError("Stocks cannot be negative")
    
    if daily_sales<0:
        raise ValueError("Daily sales cannot be negative")

    

def calculate_stock_coverage(stock, daily_sales):

    validate_inventory(stock, daily_sales)

    if daily_sales == 0:
        return None

    return stock / daily_sales


def get_inventory_status(days_remaining):

    if days_remaining is None:
        return "NO SALES DATA"

    if days_remaining < 7:
        return "LOW STOCK"

    return "SUFFICIENT STOCK"
