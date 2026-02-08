import doctest


class Laptop:
    """Класс, описывающий ноутбук."""

    def __init__(self, brand: str, ram_gb: int, battery_level: float):
        """
        Создание и подготовка к работе объекта "Ноутбук"

        :param brand: Бренд ноутбука
        :param ram_gb: Объём оперативной памяти в ГБ
        :param battery_level: Уровень заряда батареи (от 0.0 до 100.0)

        Примеры:
        >>> laptop = Laptop("Lenovo", 16, 75.0)
        """
        if not isinstance(brand, str):
            raise TypeError("Бренд должен быть типа str")
        if not brand:
            raise ValueError("Бренд не может быть пустой строкой")
        self.brand = brand

        if not isinstance(ram_gb, int):
            raise TypeError("Объём ОЗУ должен быть типа int")
        if ram_gb <= 0:
            raise ValueError("Объём ОЗУ должен быть положительным числом")
        self.ram_gb = ram_gb

        if not isinstance(battery_level, (int, float)):
            raise TypeError("Уровень заряда должен быть типа int или float")
        if not (0 <= battery_level <= 100):
            raise ValueError("Уровень заряда должен быть от 0 до 100")
        self.battery_level = battery_level

    def charge(self, amount: float) -> None:
        """
        Зарядка ноутбука на указанное количество процентов.

        :param amount: Количество процентов для зарядки
        :raise TypeError: Если amount не является числом
        :raise ValueError: Если amount отрицательный

        Примеры:
        >>> laptop = Laptop("Lenovo", 16, 50.0)
        >>> laptop.charge(20.0)
        """
        if not isinstance(amount, (int, float)):
            raise TypeError("Количество заряда должно быть типа int или float")
        if amount < 0:
            raise ValueError("Количество заряда не может быть отрицательным")
        ...

    def is_battery_low(self) -> bool:
        """
        Проверка, является ли уровень заряда низким (менее 20%).

        :return: True, если заряд ниже 20%, иначе False

        Примеры:
        >>> laptop = Laptop("Lenovo", 16, 10.0)
        >>> laptop.is_battery_low()
        True
        """
        return self.battery_level < 20

    def upgrade_ram(self, additional_gb: int) -> None:
        """
        Увеличение объёма оперативной памяти.

        :param additional_gb: Количество добавляемых ГБ
        :raise TypeError: Если additional_gb не является int
        :raise ValueError: Если additional_gb не положительный

        Примеры:
        >>> laptop = Laptop("Lenovo", 16, 75.0)
        >>> laptop.upgrade_ram(8)
        """
        if not isinstance(additional_gb, int):
            raise TypeError("Количество ГБ должно быть типа int")
        if additional_gb <= 0:
            raise ValueError("Количество ГБ должно быть положительным числом")
        ...


class Bookshelf:
    """Класс, описывающий книжную полку."""

    def __init__(self, material: str, max_books: int, current_books: int = 0):
        """
        Создание и подготовка к работе объекта "Книжная полка"

        :param material: Материал полки
        :param max_books: Максимальное количество книг на полке
        :param current_books: Текущее количество книг на полке

        Примеры:
        >>> shelf = Bookshelf("дерево", 30)
        """
        if not isinstance(material, str):
            raise TypeError("Материал должен быть типа str")
        if not material:
            raise ValueError("Материал не может быть пустой строкой")
        self.material = material

        if not isinstance(max_books, int):
            raise TypeError("Максимальное количество книг должно быть типа int")
        if max_books <= 0:
            raise ValueError("Максимальное количество книг должно быть положительным")
        self.max_books = max_books

        if not isinstance(current_books, int):
            raise TypeError("Текущее количество книг должно быть типа int")
        if current_books < 0:
            raise ValueError("Текущее количество книг не может быть отрицательным")
        if current_books > max_books:
            raise ValueError("Текущее количество книг не может превышать максимальное")
        self.current_books = current_books

    def add_books(self, count: int) -> None:
        """
        Добавление книг на полку.

        :param count: Количество добавляемых книг
        :raise TypeError: Если count не является int
        :raise ValueError: Если count не положительный или превышает свободное место

        Примеры:
        >>> shelf = Bookshelf("дерево", 30, 10)
        >>> shelf.add_books(5)
        """
        if not isinstance(count, int):
            raise TypeError("Количество книг должно быть типа int")
        if count <= 0:
            raise ValueError("Количество книг должно быть положительным числом")
        ...

    def remove_books(self, count: int) -> None:
        """
        Удаление книг с полки.

        :param count: Количество удаляемых книг
        :raise TypeError: Если count не является int
        :raise ValueError: Если count не положительный или превышает текущее количество

        Примеры:
        >>> shelf = Bookshelf("дерево", 30, 10)
        >>> shelf.remove_books(3)
        """
        if not isinstance(count, int):
            raise TypeError("Количество книг должно быть типа int")
        if count <= 0:
            raise ValueError("Количество книг должно быть положительным числом")
        ...

    def is_full(self) -> bool:
        """
        Проверка, заполнена ли полка.

        :return: True, если полка заполнена, иначе False

        Примеры:
        >>> shelf = Bookshelf("дерево", 30, 30)
        >>> shelf.is_full()
        True
        """
        return self.current_books == self.max_books


class Playlist:
    """Класс, описывающий музыкальный плейлист."""

    def __init__(self, name: str, max_tracks: int, current_tracks: int = 0):
        """
        Создание и подготовка к работе объекта "Плейлист"

        :param name: Название плейлиста
        :param max_tracks: Максимальное количество треков
        :param current_tracks: Текущее количество треков

        Примеры:
        >>> pl = Playlist("Мой плейлист", 100)
        """
        if not isinstance(name, str):
            raise TypeError("Название должно быть типа str")
        if not name:
            raise ValueError("Название не может быть пустой строкой")
        self.name = name

        if not isinstance(max_tracks, int):
            raise TypeError("Максимальное количество треков должно быть типа int")
        if max_tracks <= 0:
            raise ValueError("Максимальное количество треков должно быть положительным")
        self.max_tracks = max_tracks

        if not isinstance(current_tracks, int):
            raise TypeError("Текущее количество треков должно быть типа int")
        if current_tracks < 0:
            raise ValueError("Текущее количество треков не может быть отрицательным")
        if current_tracks > max_tracks:
            raise ValueError("Текущее количество треков не может превышать максимальное")
        self.current_tracks = current_tracks

    def add_track(self, count: int = 1) -> None:
        """
        Добавление треков в плейлист.

        :param count: Количество добавляемых треков
        :raise TypeError: Если count не является int
        :raise ValueError: Если count не положительный

        Примеры:
        >>> pl = Playlist("Мой плейлист", 100, 50)
        >>> pl.add_track(3)
        """
        if not isinstance(count, int):
            raise TypeError("Количество треков должно быть типа int")
        if count <= 0:
            raise ValueError("Количество треков должно быть положительным числом")
        ...

    def remove_track(self, count: int = 1) -> None:
        """
        Удаление треков из плейлиста.

        :param count: Количество удаляемых треков
        :raise TypeError: Если count не является int
        :raise ValueError: Если count не положительный

        Примеры:
        >>> pl = Playlist("Мой плейлист", 100, 50)
        >>> pl.remove_track(2)
        """
        if not isinstance(count, int):
            raise TypeError("Количество треков должно быть типа int")
        if count <= 0:
            raise ValueError("Количество треков должно быть положительным числом")
        ...

    def is_empty(self) -> bool:
        """
        Проверка, пуст ли плейлист.

        :return: True, если плейлист пуст, иначе False

        Примеры:
        >>> pl = Playlist("Мой плейлист", 100, 0)
        >>> pl.is_empty()
        True
        """
        return self.current_tracks == 0


if __name__ == "__main__":
    doctest.testmod()  # тестирование примеров, которые находятся в документации
