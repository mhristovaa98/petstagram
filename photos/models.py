from cloudinary.forms import CloudinaryFileField
from cloudinary.models import CloudinaryField
from django.contrib.auth import get_user_model
from django.core.validators import MinLengthValidator
from django.db import models

from pets.models import Pet

UserModel = get_user_model()
# Create your models here.
class Photo(models.Model):
    photo= CloudinaryField(
        'image'
    )
    description=models.TextField(
        max_length=300,
        validators=[
            MinLengthValidator(10),
        ],
        blank=True,
        null=True

    )
    location=models.CharField(
        max_length=30,

    )
    tagged_pets = models.ManyToManyField(
        Pet,
    )

    date_publication=models.DateTimeField(
        auto_now=True
    )
    user = models.ForeignKey(
        UserModel,
        on_delete=models.CASCADE,
    )