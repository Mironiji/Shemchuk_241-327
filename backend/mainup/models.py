from django.db import models


class Product(models.Model):

    name = models.CharField(
        max_length=200,
        verbose_name='Название товара'
    )

    category = models.CharField(
        max_length=100,
        verbose_name='Категория'
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена'
    )

    quantity = models.IntegerField(
        verbose_name='Количество на складе'
    )

    manufacturer = models.CharField(
        max_length=150,
        verbose_name='Производитель'
    )

    weight = models.FloatField(
        verbose_name='Вес товара'
    )

    in_stock = models.BooleanField(
        default=True,
        verbose_name='Есть в наличии'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата добавления'
    )

    def __str__(self):
        return self.name