from decimal import ROUND_HALF_UP, Decimal
from typing import TypedDict


class Sale(TypedDict):
    product: str
    quantity: int
    price: str


class ProductStats(TypedDict):
    quantity: int
    revenue: Decimal
    avg_price: Decimal


SalesByProduct = dict[str, ProductStats]


def aggregate_sales_by_product(sales: list[Sale]) -> SalesByProduct:
    """Агрегирует продажи по товарам и рассчитывает средневзвешенную цену.

    Для товаров с нулевым количеством продаж средняя цена равна нулю.
    """
    sales_by_product: SalesByProduct = {}
    for sale in sales:
        product = sale["product"]
        quantity = sale["quantity"]
        price = Decimal(sale["price"])
        revenue = quantity * price
        if product in sales_by_product:
            sales_by_product[product]["quantity"] += quantity
            sales_by_product[product]["revenue"] += revenue
        else:
            sales_by_product[product] = {
                "quantity": quantity,
                "revenue": revenue,
                "avg_price": Decimal("0.00"),
            }
    for product_stats in sales_by_product.values():
        product_stats["avg_price"] = (
            product_stats["revenue"] / product_stats["quantity"]
            if product_stats["quantity"] > 0
            else Decimal("0.00")
        )
    return sales_by_product


def calculate_totals(sales_by_product: SalesByProduct) -> tuple[int, Decimal]:
    """Вычисляет общие показатели по количеству и выручке."""
    total_quantity = 0
    total_revenue = Decimal("0.00")
    for product_stats in sales_by_product.values():
        total_quantity += product_stats["quantity"]
        total_revenue += product_stats["revenue"]
    return total_quantity, total_revenue


def find_leaders(sales_by_product: SalesByProduct) -> tuple[str, str]:
    """Определяет лидеров по количеству и выручке.

    При равенстве показателей выбирает первый встретившийся товар.

    Args:
        sales_by_product: Агрегированные показатели по товарам.

    Returns:
        Кортеж из названий лидеров по количеству и выручке.
        При отсутствии данных оба значения равны 'No sales data'.
    """
    quantity_leader = max(
        sales_by_product,
        key=lambda product: sales_by_product[product]["quantity"],
        default="No sales data",
    )
    revenue_leader = max(
        sales_by_product,
        key=lambda product: sales_by_product[product]["revenue"],
        default="No sales data",
    )
    return quantity_leader, revenue_leader


def print_report(
    sales_by_product: SalesByProduct,
    total_quantity: int,
    total_revenue: Decimal,
    quantity_leader: str,
    revenue_leader: str,
) -> None:
    """Выводит отчет о продажах."""
    print("Sales Report:")
    print(f"Total Quantity: {total_quantity}")
    print(f"Total Revenue: {round_money(total_revenue)}")
    print(f"Quantity Leader: {quantity_leader}")
    print(f"Revenue Leader: {revenue_leader}")
    for product, product_stats in sales_by_product.items():
        print(
            f"{product}: "
            f"Quantity Sold: {product_stats['quantity']}, "
            f"Revenue: {round_money(product_stats['revenue'])}, "
            f"Average Price: {round_money(product_stats['avg_price'])}"
        )


def round_money(value: Decimal) -> Decimal:
    """Округляет денежную сумму до двух знаков по правилу ROUND_HALF_UP."""
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def main() -> None:
    """Главная функция программы, которая агрегирует продажи, вычисляет общие показатели и выводит отчет."""
    sales: list[Sale] = [
        {"product": "Перчатки", "quantity": 10, "price": "150.00"},
        {"product": "Маски", "quantity": 20, "price": "50.00"},
        {"product": "Перчатки", "quantity": 5, "price": "150.00"},
        {"product": "Шприцы", "quantity": 30, "price": "15.00"},
        {"product": "Маски", "quantity": 10, "price": "55.00"},
        {"product": "Бахилы", "quantity": 0, "price": "5.00"},
    ]
    sales_by_product = aggregate_sales_by_product(sales)
    total_quantity, total_revenue = calculate_totals(sales_by_product)
    quantity_leader, revenue_leader = find_leaders(sales_by_product)
    print_report(
        sales_by_product, total_quantity, total_revenue, quantity_leader, revenue_leader
    )


if __name__ == "__main__":
    main()
