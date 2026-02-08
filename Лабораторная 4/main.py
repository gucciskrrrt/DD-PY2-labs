class Transport:
    """
    Базовый класс, описывающий транспортное средство.

    Атрибуты:
        _brand (str): Марка транспортного средства (непубличный, т.к. не должен меняться после создания)
        _max_speed (float): Максимальная скорость в км/ч
        _current_speed (float): Текущая скорость в км/ч
    """

    def __init__(self, brand: str, max_speed: float):
        """
        Инициализация транспортного средства.

        :param brand: Марка транспортного средства
        :param max_speed: Максимальная скорость в км/ч

        :raise TypeError: Если brand не str или max_speed не число
        :raise ValueError: Если brand пустой или max_speed не положительный
        """
        if not isinstance(brand, str):
            raise TypeError("Марка должна быть типа str")
        if not brand:
            raise ValueError("Марка не может быть пустой строкой")
        self._brand = brand

        if not isinstance(max_speed, (int, float)):
            raise TypeError("Максимальная скорость должна быть типа int или float")
        if max_speed <= 0:
            raise ValueError("Максимальная скорость должна быть положительным числом")
        self._max_speed = max_speed
        self._current_speed = 0.0

    @property
    def brand(self) -> str:
        """Марка транспортного средства (только для чтения)."""
        return self._brand

    @property
    def max_speed(self) -> float:
        """Максимальная скорость в км/ч."""
        return self._max_speed

    @property
    def current_speed(self) -> float:
        """Текущая скорость в км/ч."""
        return self._current_speed

    def accelerate(self, speed_increase: float) -> None:
        """
        Увеличение скорости транспортного средства.

        :param speed_increase: На сколько увеличить скорость (км/ч)
        :raise TypeError: Если speed_increase не число
        :raise ValueError: Если speed_increase не положительный
        """
        if not isinstance(speed_increase, (int, float)):
            raise TypeError("Увеличение скорости должно быть типа int или float")
        if speed_increase <= 0:
            raise ValueError("Увеличение скорости должно быть положительным числом")
        new_speed = self._current_speed + speed_increase
        self._current_speed = min(new_speed, self._max_speed)

    def brake(self, speed_decrease: float) -> None:
        """
        Уменьшение скорости транспортного средства.

        :param speed_decrease: На сколько уменьшить скорость (км/ч)
        :raise TypeError: Если speed_decrease не число
        :raise ValueError: Если speed_decrease не положительный
        """
        if not isinstance(speed_decrease, (int, float)):
            raise TypeError("Уменьшение скорости должно быть типа int или float")
        if speed_decrease <= 0:
            raise ValueError("Уменьшение скорости должно быть положительным числом")
        new_speed = self._current_speed - speed_decrease
        self._current_speed = max(new_speed, 0.0)

    def is_moving(self) -> bool:
        """
        Проверка, движется ли транспортное средство.

        :return: True, если текущая скорость больше 0
        """
        return self._current_speed > 0

    def __str__(self) -> str:
        return f"Транспорт {self._brand}, макс. скорость {self._max_speed} км/ч"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(brand={self._brand!r}, max_speed={self._max_speed})"


class Car(Transport):
    """
    Дочерний класс, описывающий автомобиль.

    Расширяет Transport дополнительным атрибутом fuel_level.
    Перегружает метод accelerate, т.к. для разгона автомобиля расходуется топливо.
    """

    def __init__(self, brand: str, max_speed: float, fuel_level: float = 100.0):
        """
        Инициализация автомобиля.

        :param brand: Марка автомобиля
        :param max_speed: Максимальная скорость в км/ч
        :param fuel_level: Уровень топлива в процентах (от 0 до 100)

        :raise TypeError: Если fuel_level не число
        :raise ValueError: Если fuel_level вне диапазона 0-100
        """
        super().__init__(brand, max_speed)
        if not isinstance(fuel_level, (int, float)):
            raise TypeError("Уровень топлива должен быть типа int или float")
        if not (0 <= fuel_level <= 100):
            raise ValueError("Уровень топлива должен быть от 0 до 100")
        self._fuel_level = fuel_level

    @property
    def fuel_level(self) -> float:
        """Уровень топлива в процентах."""
        return self._fuel_level

    def accelerate(self, speed_increase: float) -> None:
        """
        Увеличение скорости автомобиля с расходом топлива.

        Перегружен, т.к. разгон автомобиля, в отличие от базового транспорта,
        связан с расходом топлива. Если топливо закончилось, разгон невозможен.

        :param speed_increase: На сколько увеличить скорость (км/ч)
        :raise TypeError: Если speed_increase не число
        :raise ValueError: Если speed_increase не положительный или нет топлива
        """
        if self._fuel_level <= 0:
            raise ValueError("Невозможно разогнаться: топливо закончилось")
        super().accelerate(speed_increase)
        self._fuel_level = max(0.0, self._fuel_level - speed_increase * 0.1)

    def refuel(self, amount: float) -> None:
        """
        Заправка автомобиля.

        :param amount: Количество топлива для заправки (в процентах)
        :raise TypeError: Если amount не число
        :raise ValueError: Если amount не положительный
        """
        if not isinstance(amount, (int, float)):
            raise TypeError("Количество топлива должно быть типа int или float")
        if amount <= 0:
            raise ValueError("Количество топлива должно быть положительным числом")
        self._fuel_level = min(100.0, self._fuel_level + amount)

    def __str__(self) -> str:
        return f"Автомобиль {self.brand}, макс. скорость {self.max_speed} км/ч, топливо {self._fuel_level:.1f}%"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(brand={self.brand!r}, max_speed={self.max_speed}, fuel_level={self._fuel_level})"


class Bicycle(Transport):
    """
    Дочерний класс, описывающий велосипед.

    Расширяет Transport дополнительным атрибутом gear_count.
    Перегружает метод accelerate, т.к. у велосипеда ограничение по скорости
    зависит от текущей передачи.
    """

    def __init__(self, brand: str, max_speed: float, gear_count: int):
        """
        Инициализация велосипеда.

        :param brand: Марка велосипеда
        :param max_speed: Максимальная скорость в км/ч
        :param gear_count: Количество передач

        :raise TypeError: Если gear_count не int
        :raise ValueError: Если gear_count не положительный
        """
        super().__init__(brand, max_speed)
        if not isinstance(gear_count, int):
            raise TypeError("Количество передач должно быть типа int")
        if gear_count <= 0:
            raise ValueError("Количество передач должно быть положительным числом")
        self._gear_count = gear_count
        self._current_gear = 1

    @property
    def gear_count(self) -> int:
        """Количество передач."""
        return self._gear_count

    @property
    def current_gear(self) -> int:
        """Текущая передача."""
        return self._current_gear

    def accelerate(self, speed_increase: float) -> None:
        """
        Увеличение скорости велосипеда.

        Перегружен, т.к. эффективность разгона велосипеда зависит от текущей передачи.
        Чем выше передача, тем больший процент от запрошенного ускорения реализуется.

        :param speed_increase: На сколько увеличить скорость (км/ч)
        :raise TypeError: Если speed_increase не число
        :raise ValueError: Если speed_increase не положительный
        """
        gear_efficiency = self._current_gear / self._gear_count
        effective_increase = speed_increase * gear_efficiency
        super().accelerate(effective_increase)

    def shift_gear(self, gear: int) -> None:
        """
        Переключение передачи.

        :param gear: Номер передачи
        :raise TypeError: Если gear не int
        :raise ValueError: Если gear вне допустимого диапазона
        """
        if not isinstance(gear, int):
            raise TypeError("Номер передачи должен быть типа int")
        if not (1 <= gear <= self._gear_count):
            raise ValueError(f"Номер передачи должен быть от 1 до {self._gear_count}")
        self._current_gear = gear

    # Метод is_moving наследуется от Transport без изменений
    # Метод brake наследуется от Transport без изменений

    def __str__(self) -> str:
        return f"Велосипед {self.brand}, {self._gear_count} передач, макс. скорость {self.max_speed} км/ч"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(brand={self.brand!r}, max_speed={self.max_speed}, gear_count={self._gear_count})"
