from typing import NamedTuple, Literal, Optional, List
from enum import Enum
from dataclasses import dataclass, field


class Table(NamedTuple):
    number: int
    zone: str
    seats: int


class CoffeeType(Enum):
    ESPRESSO = "Эспрессо"
    LATTE = "Латте"
    CAPPUCCINO = "Капучино"


class DessertType(Enum):
    CROISSANT = "Круассан"
    CHEESECAKE = "Чизкейк"
    MUFFIN = "Маффин"


PortionSize = Literal["S", "M", "L"]


@dataclass
class Order:
    table: Table
    coffee: CoffeeType
    size: PortionSize
    dessert: Optional[DessertType] = None
    price: float = field(init=False)

    def __post_init__(self):
        size_prices = {"S": 2.5, "M": 3.0, "L": 3.5}
        dessert_prices = {
            DessertType.CROISSANT: 1.5,
            DessertType.CHEESECAKE: 2.0,
            DessertType.MUFFIN: 1.8
        }

        self.price = size_prices[self.size]
        if self.dessert is not None:
            self.price += dessert_prices[self.dessert]


orders: List[Order] = []


def take_order(table: Table) -> Order:
    print(f"Принимаем заказ для стола №{table.number} ({table.zone}, мест: {table.seats})")

    print("Выберите кофе:")
    for ct in CoffeeType:
        print(f"{ct.name} ({ct.value})")
    coffee_input = input("Введите тип кофе: ").strip().upper()
    coffee = CoffeeType[coffee_input]

    size_input = input("Введите размер (S/M/L): ").strip().upper()
    while size_input not in ("S", "M", "L"):
        size_input = input("Неверный ввод. Введите размер (S/M/L): ").strip().upper()

    print("ведите имя или оставьте пустым:")
    for dt in DessertType:
        print(f"- {dt.name} ({dt.value})")
    dessert_input = input("Введите десерт (или Enter): ").strip().upper()
    dessert = DessertType[dessert_input] if dessert_input else None

    return Order(table=table, coffee=coffee, size=size_input, dessert=dessert)


def print_report():
    print("ОТЧЁТ")
    for order in orders:
        dessert_str = order.dessert.value if order.dessert else "Без десерта"
        print(f"Стол {order.table.number} | {order.coffee.value} ({order.size}) + {dessert_str} = {order.price} €")
    print(f"Всего заказов: {len(orders)}")
    print(f"Выручка: {sum(o.price for o in orders):.2f} €")


if __name__ == "__main__":
    t1 = Table(1, "Окно", 4)
    t2 = Table(2, "Бар", 2)
    t3 = Table(3, "Улица", 3)

    tables = {1: t1, 2: t2, 3: t3}

    while True:
        print("Доступные столы:")
        for t in tables.values():
            print(f"{t.number}: {t.zone} ({t.seats} мест)")

        try:
            table_number = int(input("Введите номер стола (или 0 для завершения): "))
            if table_number == 0:
                break
            if table_number not in tables:
                print("Такого стола нет.")
                continue

            order = take_order(tables[table_number])
            orders.append(order)
            print(f"Заказ добавлен: {order}")
        except Exception as e:
            print(e)

    print_report()
