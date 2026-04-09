class SushiErrorException(Exception):
    def __init__(self, message, sushi):
        super().__init__(message)
        self.sushi = sushi


class TooFewRiceSushiError(SushiErrorException):
    def __init__(self, message, sushi, rice):
        super().__init__(message, sushi)
        self.rice = rice


class TooMuchRiceSushiError(SushiErrorException):
    def __init__(self, message, sushi, rice):
        super().__init__(message, sushi)
        self.rice = rice


def make_sushi(menu, sushi, rice):
    if sushi not in menu:
        raise SushiErrorException('Ошибка позиции нет в меню', sushi)
    if rice < 50:
        raise TooFewRiceSushiError('Ошибка слишком мало риса!!!', sushi, rice)
    elif rice > 100:
        raise TooMuchRiceSushiError('Ошибка: Слишком много риса!!!', sushi, rice)

    return f'Ваш заказ: {sushi} готов.'