from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

#manytomany
class ClothOwner(models.Model):
    name = models.CharField(max_length=100, default="#")



    def __str__(self):
        return self.name



class Cloth(models.Model):
    name =  models.CharField(max_length=100,blank=True)
    brand =  models.CharField(max_length=100,blank=True)
    type =  models.CharField(max_length=100,blank=True)
    category = models.CharField(max_length=100,blank=True)
    created_at = models.DateField(auto_now_add=True)
    Owner = models.ManyToManyField(ClothOwner, blank=True, null=True)

    def __str__(self):
        return f'{self.name}-{self.category}'







#onetomany
class CommentCloth(models.Model):
    cloth_choice = models.ForeignKey(Cloth, on_delete=models.CASCADE, null=True, related_name='reviews')
    description = models.TextField(blank=True)
    mark = models.FloatField(default=5.0, validators=[MinValueValidator(1.0), 
                                                      MaxValueValidator(10.0)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.cloth_choice}-{self.mark}'





#onetoone
class StateProductNumber(models.Model):
     cloth_choice = models.OneToOneField(Cloth, on_delete=models.CASCADE)
     number_cloth = models.CharField(max_length=100, default='XXXX/XXX/XXX')

def __str__(self):
        return f'{self.cloth_choice}-{self.number_cloth}'

