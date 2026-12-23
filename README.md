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
| Повышенный | 9 | Собственный пакет опубликован на TestPyPI, версия 0.1.0 |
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

Собираются wheel и sdist в dist/. Версия **0.1.0 опубликована**:
[страница пакета на TestPyPI](https://test.pypi.org/project/nkhabarova-book-catalog-221141/0.1.0/).

[Успешная публикация GitHub Actions](https://github.com/Nadezhda-Khabarova/lab8-variant9/actions/runs/51299636100).
Используется Trusted Publishing (OIDC), без сохранения API-токена в репозитории.
Доверенный издатель ограничен репозиторием Nadezhda-Khabarova/lab8-variant9,
workflow publish.yml и средой testpypi.

Публикация запускается вручную: Actions → Publish to TestPyPI → Run workflow.
Workflow проверяет pytest и flake8, собирает пакет и отправляет оба архива.
Для следующей публикации необходимо повысить версию в pyproject.toml:
повторная загрузка той же версии не допускается.

Альтернативный способ публикации через Poetry с локально настроенным токеном:

```bash
poetry config repositories.testpypi https://test.pypi.org/legacy/
poetry publish -r testpypi
```

Для этого способа аутентификации можно локально задать переменную
POETRY_PYPI_TOKEN_TESTPYPI; токен не добавлять в Git. Проверка установки:

```bash
python -m pip install --index-url https://test.pypi.org/simple/ --no-deps nkhabarova-book-catalog-221141==0.1.0
```

Проверено: установка версии 0.1.0 непосредственно с TestPyPI в отдельную папку,
импорт установленного пакета, getter/setter title и вычисляемое description.
Все проверки прошли. Локально также прошли 9 тестов pytest и flake8.

## CI и сдача

Workflow .github/workflows/ci.yml запускается при push и pull_request.
Публикация TestPyPI завершена; перед сдачей проверить зелёный статус Actions.
Затем выполнить git push --all и git push --tags и отправить ссылку боту.
