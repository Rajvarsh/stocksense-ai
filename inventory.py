
def calculate_stock_coverage(stock,daily_sales):
    days_remaining=stock/daily_sales
    return days_remaining

def get_inventory_status(days_remaining):
    if days_remaining<7:
        return "Low Stock"
    return "Sufficient Stock"

