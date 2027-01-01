Отчет по продажам с детальными и итоговыми записями

Аналитический линейный отчет, который берет чистые структурированные данные о продажах и позволяет получить простой линейный отчет с детальными и итоговыми записями.

Принимает данные в структурированном виде
Пример:
    [
        {"product": "Перчатки", "quantity": 10, "price": "150.00"},
        {"product": "Маски", "quantity": 20, "price": "50.00"},
        {"product": "Перчатки", "quantity": 5, "price": "150.00"},
        {"product": "Шприцы", "quantity": 30, "price": "15.00"},
        {"product": "Маски", "quantity": 10, "price": "55.00"},
        {"product": "Бахилы", "quantity": 0, "price": "5.00"},
    ]
Отчет сам агерирует записи и приводит денежные вычисления к типу Decimal с округлением
Отчет считает средневзвешанную цену, количество проданного товара и выручку

Использованы библиотеки decimal и typing

Чтобы развернуть проект:
    1. Клонируем проект git clone 
    2. Переходим в директорию проекта cd
    3. Создаем виртуальное окружение например через uv uv venv --python 3.9.25 и не забываем про версию питона
    4. активируем окружение
    5. восстанавливаем зависимости uv pip install -r requirements.txt

    запуск с помощью python main.py

    проверить качество кода можно с помощью 
    mypy main.py
    ruff check main.py
    ruff format --check main.py

Пример вывода:
    Sales Report:
    Total Quantity: 75
    Total Revenue: 4250.00
    Quantity Leader: Маски
    Revenue Leader: Перчатки
    Перчатки: Quantity Sold: 15, Revenue: 2250.00, Average Price: 150.00
    Маски: Quantity Sold: 30, Revenue: 1550.00, Average Price: 51.67
    Шприцы: Quantity Sold: 30, Revenue: 450.00, Average Price: 15.00
    Бахилы: Quantity Sold: 0, Revenue: 0.00, Average Price: 0.00    