from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from django.core.files.storage import default_storage

from pets.models import Pet
from photos.models import Photo
from common.models import Comment


class Command(BaseCommand):
    help = "Create sample pets and tagged photo posts for local development."

    pets = [
        ("Milo", "dog-on-bed.jpg", "2021-04-12"),
        ("Luna", "dog-on-road.jpg", "2020-09-03"),
        ("Clover", "axolotl.jpeg", "2022-02-18"),
        ("Biscuit", "dog-on-bed.jpg", "2019-11-27"),
        ("Pepper", "dog-on-road.jpg", "2023-01-09"),
        ("Nori", "axolotl.jpeg", "2021-06-30"),
        ("Waffles", "dog-on-bed.jpg", "2020-12-05"),
        ("Poppy", "dog-on-road.jpg", "2022-08-14"),
        ("Ollie", "axolotl.jpeg", "2018-05-21"),
        ("Maple", "dog-on-bed.jpg", "2023-03-11"),
    ]

    posts = [
        ("A slow morning and a very cozy blanket.", "Sofia", ["Milo", "Biscuit"]),
        ("Luna found the perfect trail for our afternoon walk.", "Vitosha", ["Luna", "Pepper"]),
        ("Clover says hello from the aquarium garden.", "Plovdiv", ["Clover", "Nori"]),
        ("Biscuit is keeping an eye on the snack cupboard.", "Varna", ["Biscuit", "Waffles"]),
        ("Pepper made a new friend at the park today.", "Burgas", ["Pepper", "Poppy"]),
        ("Nori enjoying a peaceful afternoon swim.", "Sofia", ["Nori", "Ollie"]),
        ("Waffles has claimed the sunny spot by the window.", "Ruse", ["Waffles", "Maple"]),
        ("Poppy is ready for another mountain adventure.", "Bansko", ["Poppy", "Luna"]),
        ("Ollie watching bubbles drift by.", "Plovdiv", ["Ollie", "Clover"]),
        ("Maple's first visit to the neighborhood garden.", "Sofia", ["Maple", "Milo"]),
    ]

    comments = [
        ("That blanket looks like the coziest place in Sofia!", "A slow morning and a very cozy blanket."),
        ("Milo and Biscuit clearly know how to enjoy a lazy day.", "A slow morning and a very cozy blanket."),
        ("Luna looks so happy on the trail. Where does it lead?", "Luna found the perfect trail for our afternoon walk."),
        ("Pepper is a great hiking buddy!", "Luna found the perfect trail for our afternoon walk."),
        ("Clover looks curious about everything in the aquarium.", "Clover says hello from the aquarium garden."),
        ("Such a lovely little underwater world!", "Clover says hello from the aquarium garden."),
        ("Biscuit, we see you guarding those snacks!", "Biscuit is keeping an eye on the snack cupboard."),
        ("Waffles looks like the perfect partner in snack patrol.", "Biscuit is keeping an eye on the snack cupboard."),
        ("Pepper made a friend already. What a sweet moment!", "Pepper made a new friend at the park today."),
        ("Poppy is ready to join the next park adventure.", "Pepper made a new friend at the park today."),
        ("Nori looks completely at home in the water.", "Nori enjoying a peaceful afternoon swim."),
        ("Those bubbles must be fascinating to Ollie too!", "Nori enjoying a peaceful afternoon swim."),
        ("Waffles has picked the best sunny seat in the house.", "Waffles has claimed the sunny spot by the window."),
        ("Maple looks ready to share that warm patch of sunlight.", "Waffles has claimed the sunny spot by the window."),
        ("Poppy has the right idea: one more mountain walk!", "Poppy is ready for another mountain adventure."),
        ("Luna looks like a confident trail guide.", "Poppy is ready for another mountain adventure."),
        ("Ollie watching the bubbles is such a peaceful scene.", "Ollie watching bubbles drift by."),
        ("Clover would probably love this aquarium visit too.", "Ollie watching bubbles drift by."),
        ("Maple's first garden trip looks like a success.", "Maple's first visit to the neighborhood garden."),
        ("Milo seems pleased to show Maple around the neighborhood.", "Maple's first visit to the neighborhood garden."),
    ]

    def handle(self, *args, **options):
        pets_by_name = {}
        for name, image_name, birthday in self.pets:
            pet, _ = Pet.objects.get_or_create(
                name=name,
                defaults={
                    "personal_photo": f"http://127.0.0.1:8000/static/images/{image_name}",
                    "date_of_birth": birthday,
                },
            )
            pets_by_name[name] = pet

        image_dir = Path(settings.BASE_DIR) / "static" / "images"
        image_names = [image_name for _, image_name, _ in self.pets]
        stored_images = {}
        for image_name in set(image_names):
            storage_name = f"seed/{image_name}"
            if not default_storage.exists(storage_name):
                with (image_dir / image_name).open("rb") as source:
                    default_storage.save(storage_name, File(source))
            stored_images[image_name] = storage_name

        for index, (description, location, tagged_names) in enumerate(self.posts):
            photo_name = stored_images[image_names[index]]
            photo, created = Photo.objects.get_or_create(
                description=description,
                defaults={"photo": photo_name, "location": location},
            )
            if created:
                photo.tagged_pets.set(pets_by_name[name] for name in tagged_names)

        photos_by_description = {photo.description: photo for photo in Photo.objects.filter(
            description__in={description for _, description in self.comments}
        )}
        for comment_text, photo_description in self.comments:
            Comment.objects.get_or_create(
                comment=comment_text,
                to_photo=photos_by_description[photo_description],
            )

        self.stdout.write(self.style.SUCCESS("Created or found 10 sample pets, 10 photo posts, and 20 comments."))
