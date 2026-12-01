from django.contrib.auth import get_user_model
from django.db import models
from django.template.defaultfilters import slugify

UserModel = get_user_model()

# Create your models here.

class Pet(models.Model):
    name = models.CharField(
        max_length=30
    )
    personal_photo = models.URLField()
    date_of_birth = models.DateField(
        null=True,
        blank=True
    )
    slug = models.SlugField(
        unique=True,
        null=True,
        editable=False,
    )

    user = models.ForeignKey(
        UserModel,
        on_delete=models.CASCADE,
    )

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.slug = slugify(f'{self.name}-{self.id}')
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name