from django.db import models

from django.core.validators import MaxValueValidator, MinValueValidator


class phones(models.Model):
    name = models.CharField(max_length=100)
    size = models.TextField(max_length=100)
    price = models.TextField(max_length=100)
    weight = models.TextField(max_length=100)
    processor = models.TextField(max_length=100)
    camera = models.TextField(max_length=100)
    battery = models.TextField(max_length=100)
    description = models.TextField(max_length=10000)




class StateNumberPhone(models.Model):
    phone_choice = models.OneToOneField(phones, on_delete=models.CASCADE)
    number_phone = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.phone_choice}-{self.number_phone}'

    

class CommentPhone(models.Model):
    phone_choice = models.ForeignKey(phones, on_delete=models.CASCADE, null=True, related_name='reviews')
    description = models.TextField(blank=True)
    mark = models.FloatField(default=5.0, validators=[MinValueValidator(1.0), 
                                                      MaxValueValidator(10.0)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.phone_choice}-{self.mark}'
