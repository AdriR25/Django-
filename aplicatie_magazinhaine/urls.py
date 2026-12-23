from django.urls import path
from . import views
from django.urls import path, re_path

urlpatterns = [
    path("", views.index, name="index"),
    path("pagina", views.functie, name="pagina"),
    path("info/", views.info_server, name="info_server"),
    path("log/", views.log_view, name="log"),
    path("istoric/", views.istoric_view, name="istoric"),
    path("despre/", views.despre_view, name="despre"),
    re_path(r"^accesare(?P<id>\d+)/?$", views.accesare_detaliu_view, name="accesare_detaliu"),
]
