import random

from django.db import transaction
from faker import Faker

from .models import Product

fk = Faker('ru_RU')

def gentestdata():
    product_names = [
        'Штангенциркуль',
        'Штуцер',
        'Кронцшпихель',
        'Пупельдуперс',
        'Рашпиль',
        'Кухельбаумен',
        'Лопата',
        'Плитка',
        'Дрель',
        'Гвозди'
    ]

    categories = [
        'Инструменты',
        'Стройматериалы',
        'Электроинструменты',
        'Отделочные материалы'
    ]

    manufacturers = [
        'Bosch',
        'Borsch',
        'Knauf',
        'DeWalt',
        'Hilti',
        'Технониколь'
    ]

    with transaction.atomic():
        for i in range(100):
            new_product = Product()
            new_product.name = random.choice(product_names)
            new_product.category = random.choice(categories)
            new_product.price = round(
                random.uniform(100, 50000),
                2
            )
            new_product.quantity = random.randint(1, 500)
            new_product.manufacturer = random.choice(manufacturers)
            new_product.weight = round(
                random.uniform(0.1, 100),
                2
            )
            new_product.in_stock = random.random() > 0.2
            new_product.save()
    print('OK gentestdata()')