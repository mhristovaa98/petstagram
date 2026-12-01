from django.contrib import admin

from photos.models import Photo


# Register your models here.
@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ['location','date_publication','tagged_pet_list']

    @staticmethod
    def tagged_pet_list(obj):
        return ', '.join(p.name for p in obj.tagged_pets.all())