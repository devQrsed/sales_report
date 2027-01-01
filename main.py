from decimal import Decimal, ROUND_HALF_UP


def calculate_total_sales(sales):
    total_sales = {}
    for sale in sales:
        product = sale['product']
        quantity = sale['quantity']
        price = Decimal(sale['price'])
        revenue = quantity * price
        if product in total_sales:
            total_sales[product]['quantity'] += quantity
            total_sales[product]['revenue'] += revenue
        else:
            total_sales[product] = {}
            total_sales[product]['quantity'] = quantity
            total_sales[product]['revenue'] = revenue
    for sale in total_sales.values():
        sale['avg_price'] = sale['revenue'] / sale['quantity'] if sale['quantity'] > 0 else Decimal('0.00')    
    return total_sales

def overall_sales_figures(sales):
    total_quantity = 0
    total_revenue = Decimal('0.00')
    for sale in sales.values():
        total_quantity += sale['quantity']
        total_revenue += sale['revenue']
    return total_quantity, total_revenue

def identifying_leaders(total_sales):
    quantity_leader = max(total_sales, key= lambda product: total_sales[product]['quantity'], default='No sales data')
    revenue_leader = max(total_sales, key= lambda product: total_sales[product]['revenue'], default='No sales data')
    return quantity_leader, revenue_leader

def output_report_data(total_sales, total_quantity, total_revenue, quantity_leader, revenue_leader):
    print("Sales Report:")
    print(f"Total Quantity: {total_quantity}")
    print(f"Total Revenue: {total_revenue.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
    print(f"Quantity Leader: {quantity_leader}")
    print(f"Revenue Leader: {revenue_leader}")
    for product, sale in total_sales.items():
        print(f"{product}: Quantity Sold: {sale['quantity']}, Revenue: {sale['revenue'].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}, Average Price: {sale['avg_price'].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")


sales = [
    {'product': 'Перчатки', 'quantity': 10, 'price': '150.00'},
    {'product': 'Маски', 'quantity': 20, 'price': '50.00'},
    {'product': 'Перчатки', 'quantity': 5, 'price': '150.00'},
    {'product': 'Шприцы', 'quantity': 30, 'price': '15.00'},
    {'product': 'Маски', 'quantity': 10, 'price': '55.00'},
    {'product': 'Бахилы', 'quantity': 0, 'price': '5.00'},
]

total_sales = calculate_total_sales(sales)
total_quantity, total_revenue = overall_sales_figures(total_sales)
quantity_leader, revenue_leader = identifying_leaders(total_sales)
output_report_data(total_sales, total_quantity, total_revenue, quantity_leader, revenue_leader)