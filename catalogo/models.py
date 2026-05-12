import datetime
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

def current_year():
    return datetime.date.today().year
# Create your models here.
class Libro(models.Model):
    titolo = models.CharField(max_length=200)
    autore = models.CharField(max_length=100)
    anno_pubblicazione = models.IntegerField(
        validators=[
            MinValueValidator(0), # type: ignore
            MaxValueValidator(current_year()) # type: ignore
        ], 
        help_text="Inserisci un anno valido (non negativo e non superiore all'anno corrente)."
    )

    def __str__(self):
        return self.titolo