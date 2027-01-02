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
    path("colaboratori/", views.colaboratori_view, name="colaboratori"),
    path("produse/", views.produse_view, name="produse"),
    path("contact/", views.contact_view, name="contact"),
    path("cos_virtual/", views.cos_virtual_view, name="cos_virtual"),
    path("pagina_principala/", views.pagina_principala_view, name="pagina_principala"),
    path("in-lucru/", views.in_lucru, name="in_lucru"),
]
