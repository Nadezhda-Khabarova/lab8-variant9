# Лабораторная работа №8. Экосистемы Python

ФИО: Хабарова Надежда Николаевна  
Группа: 221141  
Вариант: 9

## Задания варианта

| Уровень | № | Реализация |
| --- | --- | --- |
| Средний | 9 | Класс Book: title с getter/setter, description только для чтения |
| Средний | 1 | Проект Poetry: pyproject.toml, poetry.lock |
| Средний | 6 | Конфигурация .flake8 |
| Повышенный | 9 | Собственный пакет; публикация на TestPyPI требует завершения |
| Повышенный | 2 | GitHub Actions: pytest, flake8 и сборка на Python 3.10/3.12 |

## Установка и проверка

Нужен Python 3.10 или новее. Выполнять из папки проекта:

```bash
python -m pip install poetry==2.2.1
poetry install
poetry run pytest -v
poetry run flake8 src tests
poetry build
```

В Windows вместо python можно использовать py.

## Пример

```python
from book_catalog import Book

book = Book("  Капитанская дочка  ", "Александр Пушкин")
print(book.title)
book.title = "Евгений Онегин"
print(book.description)
```

Пустое название вызывает ValueError, значение другого типа — TypeError.
Неудачное присваивание сохраняет старое название. description вычисляется
из текущих значений и недоступно для присваивания.

## Публикация на TestPyPI

Собираются wheel и sdist в dist/. Публикация пока не подтверждена.
Нужен аккаунт https://test.pypi.org с подтверждённой почтой и API-токеном.
Токен хранить локально, не добавлять в Git и не отправлять в чат.

```bash
poetry config repositories.testpypi https://test.pypi.org/legacy/
poetry publish -r testpypi
```

Для аутентификации можно локально задать переменную
POETRY_PYPI_TOKEN_TESTPYPI. После публикации проверить установку:

```bash
python -m pip install --index-url https://test.pypi.org/simple/ --no-deps nkhabarova-book-catalog-221141==0.1.0
```

## CI и сдача

Workflow .github/workflows/ci.yml запускается при push и pull_request.
Перед сдачей проверить зелёный статус Actions и завершить публикацию TestPyPI.
Затем выполнить git push --all и git push --tags и отправить ссылку боту.
