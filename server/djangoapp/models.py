from django.db import models


class CarMake(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class CarModel(models.Model):
    name = models.CharField(max_length=100)
    car_make = models.ForeignKey(
        CarMake,
        on_delete=models.CASCADE,
        related_name='car_models'
    )
    type = models.CharField(max_length=50)
    year = models.IntegerField()
    mileage = models.IntegerField(default=0)
    dealer_id = models.IntegerField(default=0)

    class Meta:
        unique_together = ('name', 'car_make', 'year', 'dealer_id')

    def __str__(self):
        return f"{self.car_make.name} {self.name} ({self.year})"