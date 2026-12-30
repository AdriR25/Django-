from django.conf import settings
from django.utils import timezone


def date_firma_context(request):
    return {
        "date_firma": getattr(settings, "DATE_FIRMA", {}),
        "an_curent": timezone.now().year,
        "ip_client": getattr(request, "ip_client", "necunoscut"),
        "ip_utilizator": getattr(request, "ip_client", "necunoscut"),
    }