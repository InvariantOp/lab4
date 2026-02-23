"""Entry point for Lab 4. Runs all functions and handles exceptions."""

from __future__ import annotations

import exceptions_module as em
from custom_exceptions import (
    InvalidQuantityError,
    PaymentProcessingError,
)


def run_all_functions() -> None:
    """Step 9: Call all functions and finish correctly."""
    print("ШАГ 1: функции без обработчиков")
    try:
        em.validate_price(-10)
    except ValueError as error:
        print("Обработано в main (цена):", error)

    try:
        em.validate_quantity(0)
    except ValueError as error:
        print("Обработано в main (количество):", error)

    print("\nШАГ 2: общий обработчик Exception")
    em.calculate_average_price(100.0, 0)

    print("\nШАГ 3: finally")
    em.process_payment(-5)

    print("\nШАГ 4: несколько обработчиков")
    em.parse_order_data({"price": "abc", "quantity": "2"})
    em.get_item_from_list([1, 2, 3], 100)

    print("\nШАГ 5: преобразование и raise")
    em.convert_to_integer("не число")
    em.calculate_discount(-100.0, 10.0)

    print("\nШАГ 6-7: пользовательские исключения")
    try:
        em.simulate_payment_error(False)
    except PaymentProcessingError as error:
        print("Обработано в main (оплата):", error)

    try:
        em.check_quantity_with_custom_exception(0)
    except InvalidQuantityError as error:
        print("Обработано в main (количество):", error)

    em.check_price_with_custom_exception(-1.0)

    print("\nШАГ 8: прикладная логика")
    try:
        em.calculate_shipping_cost(0)
    except ValueError as error:
        print("Доставка:", error)

    try:
        em.apply_coupon(100.0, "BADCODE")
    except ValueError as error:
        print("Купон:", error)

    try:
        em.validate_user_age(16)
    except PermissionError as error:
        print("Возраст:", error)

    print("\nПрограмма завершилась корректно.")


if __name__ == "__main__":
    run_all_functions()
