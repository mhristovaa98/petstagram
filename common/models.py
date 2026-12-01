from django.contrib.auth import get_user_model
from django.db import models

from photos.models import Photo

UserModel = get_user_model()
# Create your models here.
class Comment(models.Model):
    comment = models.TextField(
        max_length=300,
    )
    pub_date = models.DateTimeField(
        auto_now_add=True
    )
    to_photo = models.ForeignKey(
        Photo,
        on_delete=models.CASCADE,
    )

    user = models.ForeignKey(
        UserModel,
        on_delete=models.CASCADE,
    )

    class Meta:
        ordering = ['-pub_date']


class Like(models.Model):
    to_photo = models.ForeignKey(
        Photo,
        on_delete=models.CASCADE,
    )
    user = models.ForeignKey(
        UserModel,
        on_delete=models.CASCADE,
    )