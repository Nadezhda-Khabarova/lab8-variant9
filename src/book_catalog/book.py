"""Модель книги с проверкой присваиваемых значений."""


class Book:
    """Название доступно через property с getter и setter."""

    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("Название должно быть строкой")
        if not value.strip():
            raise ValueError("Название не может быть пустым")
        self._title = value.strip()

    @property
    def description(self) -> str:
        """Вычисляемое свойство только для чтения."""
        return f"{self.author}: {self.title}"
