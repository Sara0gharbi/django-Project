from django.urls import path
from . import views

app_name = "todoApp"

urlpatterns = [
    path("", views.list_view, name="list"),
    path("edit/<int:pk>/", views.edit_View, name="edit"),
    path("delete/<int:pk>/", views.delete_View, name="delete"),
]