from django.urls import path, include

from photos import views

app_name='photos'
urlpatterns = [
    path('photos/', views.photos_add, name='add'),
    path('<int:pk>', include([
        path('', views.photos_details, name='details'),
        path('edit/', views.PhotoEditView.as_view(), name='edit'),
        path('delete/', views.PhotoDeleteView.as_view(), name='delete'),
    ])),
]