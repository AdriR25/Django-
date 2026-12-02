from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("pagina", views.functie, name="pagina"),
    path("info/", views.info_server, name="info_server"),
    path("log/", views.log_view, name="log"),
]