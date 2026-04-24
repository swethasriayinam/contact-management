from django.db import models
from django.core.validators import RegexValidator

# Create your models here.

class Contact(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(
        max_length=15, 
        blank=True,
        validators=[RegexValidator(
            regex=r'^\+?1?[-.\s]?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})$',
            message='Enter a valid phone number.'
        )]
    )

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
