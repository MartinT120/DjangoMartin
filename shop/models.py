from django.db import models


class Category(models.Model):
    name = models.CharField("Име на категория", max_length=100)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField("Модел / Продукт", max_length=200)
    price = models.DecimalField("Цена (€)", max_digits=8, decimal_places=2)
    description = models.TextField("Описание и характеристики", blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Категория",
    )

    def __str__(self):
        return f"{self.name} ({self.category.name})"
