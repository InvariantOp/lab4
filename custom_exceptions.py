class InvalidPriceError(Exception):
    """Исключение возникает при некорректной цене."""


class InvalidQuantityError(Exception):
    """Исключение возникает при некорректном количестве."""


class PaymentProcessingError(Exception):
    """Исключение возникает при ошибке обработки платежа."""
