from django.db.models import Prefetch
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DeleteView, DetailView

from pets.forms import PetCreateForm, PetEditForm, PetDeleteForm
from pets.models import Pet
from photos.models import Photo


# Create your views here.
class PetsCreateView(CreateView):
    model = Pet
    form_class = PetCreateForm
    template_name = 'pets/pet-add-page.html'
    success_url = reverse_lazy('accounts:profile', kwargs={'pk': 1})

    def get_success_url(self):
        return reverse(
            'accounts:profile',
            kwargs={
                'pk':self.request.user.id
            }
        )

    def form_valid(self, form):
        self.object = form.save(commit=False)
        self.object.user = self.request.user
        self.object.save()
        return super().form_valid(form)


class PetDetailsView(DetailView):
    queryset = Pet.objects.prefetch_related(
        Prefetch(
            'photo_set',
            queryset=Photo.objects.prefetch_related('tagged_pets', 'like_set')
        )
    )

    slug_url_kwarg = 'pet_slug'
    template_name = 'pets/pet-details-page.html'


class PetEditView(UpdateView):
    model = Pet
    form_class = PetEditForm
    template_name = 'pets/pet-edit-page.html'
    slug_url_kwarg = 'pet_slug'

    def get_success_url(self):
        return reverse(
            'pets:details',
            kwargs={
                'username': "username",
                'pet_slug': self.object.slug,
            }
        )

class PetDeleteView(DeleteView):
    model = Pet
    form_class = PetDeleteForm
    template_name = 'pets/pet-delete-page.html'
    slug_url_kwarg = 'pet_slug'
    success_url = reverse_lazy('accounts:profile', kwargs={'pk': 1})

    def get_initial(self):
        return self.object.__dict__

    def get_form_kwargs(self, **kwargs):
        kwargs = super().get_form_kwargs()
        kwargs.update({
            "data": self.object.__dict__,
        })
        return kwargs

