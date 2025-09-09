from django.db import models
from django.core.exceptions import ValidationError

class Source(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Quote(models.Model):
    text = models.TextField(unique=True)
    source = models.ForeignKey(Source, on_delete=models.CASCADE, related_name='quotes')
    weight = models.PositiveIntegerField(default=1)
    views = models.PositiveIntegerField(default=0)  # Исправлено название поля
    likes = models.IntegerField(default=0)
    dislikes = models.IntegerField(default=0)

    def __str__(self):
        return self.text[:50]

    def clean(self):
        if Quote.objects.filter(source=self.source).count() >= 3 and not self.pk:
            raise ValidationError("Один источник не может иметь более трёх цитат.")
