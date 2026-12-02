from datetime import datetime
from urllib.parse import urlparse
from django.http import HttpResponse
from django.shortcuts import render


# pct 4, pct 7 - formatare data in limba romana
ZILE_SAPTAMANA = [
    "Luni", "Marți", "Miercuri", "Joi", "Vineri", "Sâmbătă", "Duminică"
]
LUNI_RO = [
    "ianuarie", "februarie", "martie", "aprilie", "mai", "iunie",
    "iulie", "august", "septembrie", "octombrie", "noiembrie", "decembrie"
]


def formataza_data_ro(data_obj, format_str="%A, %d %B %Y"):
    zi_sapt = ZILE_SAPTAMANA[data_obj.weekday()]
    zi_luna = data_obj.strftime("%d").lstrip("0")
    nume_luna = LUNI_RO[data_obj.month - 1].capitalize()
    an = data_obj.strftime("%Y")

    if format_str == "%A, %d %B %Y":
        return f"{zi_sapt}, {zi_luna} {nume_luna} {an}"

    fmt = format_str.replace("%A", zi_sapt).replace("%B", nume_luna)
    return data_obj.strftime(fmt)


# pct 5 - Clasa Accesare
class Accesare:
    contor_id = 1

    def __init__(self, ip_client, url="/", parametri=None):
        self.id = Accesare.contor_id
        Accesare.contor_id += 1
        self.ip_client = ip_client
        self.url = url
        self.parametri = parametri if parametri is not None else {}
        self.data = datetime.now()

    # pct 5 - lista de parametri ca lista de tupluri (nume, valoare sau None)
    def lista_parametri(self):
        rezultat = []
        for cheie, valoare in self.parametri.items():
            rezultat.append((cheie, None if valoare == "" else valoare))
        return rezultat

    # pct 6 - metode url si pagina
    def string_url(self):
        return self.url

    def pagina(self):
        parsed = urlparse(self.url)
        return parsed.path if parsed.path else "/"

    # pct 7, pct 10 - calcul data si ora
    def calculeaza_data(self, format_sau_tip=""):
        data_ro = formataza_data_ro(self.data, "%A, %d %B %Y")
        ora_ro = self.data.strftime("%H:%M:%S")

        if format_sau_tip == "zi":
            return f"<p>Data: {data_ro}</p>"
        if format_sau_tip == "timp":
            return f"<p>Ora: {ora_ro}</p>"
        return f"<p>Data: {data_ro}</p>\n            <p>Ora: {ora_ro}</p>"

    # pct 9 - reprezentare string in format "camp: valoare"
    def __str__(self):
        return (
            f"id: {self.id}, "
            f"ip: {self.ip_client}, "
            f"string_url: {self.string_url()}, "
            f"pagina: {self.pagina()}, "
            f"calculeaza_data: {self.calculeaza_data()}, "
            f"lista_parametri: {self.lista_parametri()}"
        )
ISTORIC_ACCESARI = [] #lab 2 - pct 1


def _creeaza_accesare(request):
    ip = getattr(request, "ip_client", request.META.get("REMOTE_ADDR"))
    url_complet = request.build_absolute_uri()
    params = request.GET.dict()
    accesare = Accesare(ip_client=ip, url=url_complet, parametri=params)
    ISTORIC_ACCESARI.append(accesare)
    # pct 9 - Afisare in consola la fiecare accesare
    print(accesare)
    return accesare


# pct 3 & pct 5 & pct 9 - Pagina principala
def index(request):
    _creeaza_accesare(request)
    return HttpResponse(
        "Alma este un magazin de haine online, create din materiale naturale de croitori talentati. "
        "Acesta contine o gama larga de produse pentru femei, precum bluze, rochii, fuste, pantaloni si pantofi. "
        "Cumparatorul se va putea loga pe site si plasa o comanda, produsele pot fi adaugate in cos, "
        "iar filtrarea si selectia produselor se pot realiza pe baza criteriilor alese."
    )


def functie(request):
    accesare = _creeaza_accesare(request)
    data_ro = formataza_data_ro(accesare.data, "%A, %d %B %Y")
    return HttpResponse(f"ID: {accesare.id} <br> Data crearii: {data_ro}")


# pct 4, pct 7, pct 9, pct 10 - Pagina /info
def info_server(request):
    accesare = _creeaza_accesare(request)
    param_data = request.GET.get("data", "")
    sectiune_data_ora = accesare.calculeaza_data(param_data)

    html_content = f"""
    <html>
        <head>
            <title>Informații despre server</title>
        </head>
        <body>
            <h1>Informații despre server</h1>
            <h2>Data și ora</h2>
            {sectiune_data_ora}
        </body>
    </html>
    """
    return HttpResponse(html_content)

def log_view(request): # lab2 - pct 1
    _creeaza_accesare(request)

    param_ultimele = request.GET.get("ultimele")
    accesari_de_afisat = ISTORIC_ACCESARI
    mesaj_eroare = None

    if param_ultimele is not None:
        try:
            n = int(param_ultimele)
            if n < 0:
                return HttpResponse(
                    "Eroare: parametrul 'ultimele' trebuie sa fie un numar intreg pozitiv.",
                    status=400,
                )
        except ValueError:
            return HttpResponse(
                "Eroare: parametrul 'ultimele' trebuie sa fie o valoare numerica intreaga.",
                status=400,
            )

        k = len(ISTORIC_ACCESARI)
        if n > k:
            accesari_de_afisat = ISTORIC_ACCESARI
            mesaj_eroare = f"Exista doar {k} accesari fata de {n} accesari cerute"
        else:
            accesari_de_afisat = ISTORIC_ACCESARI[-n:] if n > 0 else []

    elemente_lista = "".join(f"<li>{acc}</li>" for acc in accesari_de_afisat)
    html_eroare = f"<p><strong>{mesaj_eroare}</strong></p>" if mesaj_eroare else ""

    html_content = f"""
    <html>
        <head>
            <title>Jurnal accesări</title>
        </head>
        <body>
            <h1>Jurnal accesări</h1>
            <ul>
                {elemente_lista}
            </ul>
            {html_eroare}
        </body>
    </html>
    """
    return HttpResponse(html_content)