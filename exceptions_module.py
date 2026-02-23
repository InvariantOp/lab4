"""Module with functions demonstrating exception handling (Lab 4)."""

from __future__ import annotations

from typing import Any

from custom_exceptions import (
    InvalidPriceError,
    InvalidQuantityError,
    PaymentProcessingError,
)


# ШАГ 1: функции без обработчиков (генерируют исключения)
def validate_price(price: float) -> float:
    """Step 1: Validate product price."""
    if price <= 0:
        raise ValueError("Цена должна быть больше нуля.")
    return price


def validate_quantity(quantity: int) -> int:
    """Step 1: Validate product quantity."""
    if quantity <= 0:
        raise ValueError("Количество должно быть больше нуля.")
    return quantity


# ШАГ 2: один обработчик общего типа Exception
def calculate_average_price(total: float, count: int) -> float:
    """Step 2: Calculate average with general exception handler."""
    try:
        if count == 0:
            raise ZeroDivisionError("Количество не может быть равно нулю.")
        return total / count
    except Exception as error:
        print("Ошибка при вычислении среднего значения:", error)
        return 0.0


# ШАГ 3: try/except + finally
def process_payment(amount: float) -> bool:
    """Step 3: Process payment with finally block."""
    try:
        if amount <= 0:
            raise ValueError("Сумма платежа должна быть положительной.")
        print("Платёж успешно обработан:", amount)
        return True
    except Exception as error:
        print("Ошибка при обработке платежа:", error)
        return False
    finally:
        print("Операция обработки платежа завершена.")


# ШАГ 4: несколько обработчиков разных типов
def parse_order_data(data: dict[str, Any]) -> float:
    """Step 4: Parse order data and handle different exceptions."""
    try:
        price = float(data["price"])
        quantity = int(data["quantity"])
        return price * quantity
    except KeyError:
        print("Отсутствует обязательное поле.")
        return 0.0
    except ValueError:
        print("Некорректный тип данных.")
        return 0.0
    except TypeError:
        print("Некорректная структура данных.")
        return 0.0


def get_item_from_list(items: list[Any], index: int) -> Any:
    """Step 4: Get item by index with multiple handlers."""
    try:
        return items[index]
    except IndexError:
        print("Индекс вне диапазона.")
        return None
    except TypeError:
        print("Некорректный тип индекса.")
        return None
    except Exception:
        print("Неизвестная ошибка.")
        return None


# ШАГ 5: функция генерирует исключения и обрабатывает внутри себя
def convert_to_integer(value: Any) -> int:
    """Step 5: Convert value to int and handle conversion errors."""
    try:
        return int(value)
    except ValueError:
        print("Невозможно преобразовать строку в число.")
        return 0
    except TypeError:
        print("Передан некорректный тип.")
        return 0
    except Exception:
        print("Неизвестная ошибка преобразования.")
        return 0


# ШАГ 5: генерация исключений с помощью raise (и демонстрация finally)
def calculate_discount(price: float, percent: float) -> float:
    """Step 5: Calculate discount with raise and finally."""
    try:
        if price <= 0:
            raise ValueError("Некорректная цена.")
        if percent < 0 or percent > 100:
            raise ValueError("Некорректный процент скидки.")
        return price - price * percent / 100
    except ValueError as error:
        print("Ошибка при расчёте скидки:", error)
        return price
    finally:
        print("Расчёт скидки завершён.")


# ШАГ 6-7: пользовательские исключения + функции, использующие их
def check_quantity_with_custom_exception(quantity: int) -> int:
    """Step 7: Raise custom exception for invalid quantity."""
    if quantity <= 0:
        raise InvalidQuantityError(
            "Количество не может быть меньше или равно нулю."
        )
    return quantity


def check_price_with_custom_exception(price: float) -> float:
    """Step 7: Raise and handle custom exception for invalid price."""
    try:
        if price <= 0:
            raise InvalidPriceError(
                "Цена не может быть отрицательной или равной нулю."
            )
        return price
    except InvalidPriceError as error:
        print("Обработано пользовательское исключение:", error)
        return 0.0


def simulate_payment_error(success: bool) -> bool:
    """Step 6: Raise custom payment error."""
    if not success:
        raise PaymentProcessingError("Ошибка обработки платежа.")
    return True


# ШАГ 8: прикладная логика (реальная предметная область)
def calculate_shipping_cost(weight: float) -> float:
    """Step 8: Calculate shipping cost by weight."""
    if weight <= 0:
        raise ValueError("Вес должен быть положительным.")
    return weight * 5


def apply_coupon(price: float, code: str) -> float:
    """Step 8: Apply coupon code to price."""
    if code != "SALE10":
        raise ValueError("Купон недействителен.")
    return price * 0.9


def validate_user_age(age: int) -> bool:
    """Step 8: Validate that user is adult."""
    if age < 18:
        raise PermissionError("Пользователь должен быть совершеннолетним.")
    return True
