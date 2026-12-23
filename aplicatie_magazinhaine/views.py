from datetime import datetime
from urllib.parse import urlparse
from django.http import HttpResponse
from django.shortcuts import render
from collections import Counter


# pct 4, pct 7 - formatare data in limba romana
ZILE_SAPTAMANA = [
    "Luni", "Marți", "Miercuri", "Joi", "Vineri", "Sâmbătă", "Duminică"
]
LUNI_RO = [
    "ianuarie", "februarie", "martie", "aprilie", "mai", "iunie",
    "iulie", "august", "septembrie", "octombrie", "noiembrie", "decembrie"
]

# lab 2, pct 5
def istoric_view(request):
    _creeaza_accesare(request)
    return HttpResponse(
        "<h1>Istoric</h1>"
        "<p>Aici se poate vizualiza istoricul magazinului Alma.</p>"
    )


def despre_view(request):
    _creeaza_accesare(request)
    return HttpResponse(
        "<h1>Despre noi</h1>"
        "<p>Alma creează haine din materiale naturale.</p>"
    )


def accesare_detaliu_view(request, id):
    _creeaza_accesare(request)
    id_int = int(id)
    accesare = next((acc for acc in ISTORIC_ACCESARI if acc.id == id_int), None)

    if accesare is None:
        return HttpResponse(
            f"<h1>Accesare negăsită</h1><p>Nu există nicio accesare cu ID-ul {id_int}.</p>",
            status=404,
        )

    parametri_html = accesare.lista_parametri()
    html_content = f"""
    <html>
        <head>
            <title>Accesare #{accesare.id}</title>
        </head>
        <body>
            <h1>Detalii accesare #{accesare.id}</h1>
            <ul>
                <li><strong>ID:</strong> {accesare.id}</li>
                <li><strong>IP client:</strong> {accesare.ip_client}</li>
                <li><strong>URL complet:</strong> {accesare.string_url()}</li>
                <li><strong>Pagină:</strong> {accesare.pagina()}</li>
                <li><strong>Data și ora:</strong> {accesare.calculeaza_data()}</li>
                <li><strong>Parametri:</strong> {parametri_html}</li>
            </ul>
        </body>
    </html>
    """
    return HttpResponse(html_content)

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

def log_view(request): #lab2 - pct 1, 2
    _creeaza_accesare(request)

    param_ultimele = request.GET.get("ultimele")
    param_accesari = request.GET.get("accesari")
    lista_iduri_raw = request.GET.getlist("iduri")
    param_dubluri = request.GET.get("dubluri", "false").strip().lower()
    permite_dubluri = param_dubluri == "true"

    accesari_de_afisat = ISTORIC_ACCESARI
    mesaj_eroare = None

    if lista_iduri_raw:
        iduri_cerute = []
        for bucata in lista_iduri_raw:
            for element in bucata.split(","):
                element = element.strip()
                if not element:
                    continue
                try:
                    iduri_cerute.append(int(element))
                except ValueError:
                    return HttpResponse(
                        "Eroare: parametrul 'iduri' trebuie sa contina doar valori numerice intregi.",
                        status=400,
                    )

        if not permite_dubluri:
            iduri_unice = []
            vazute = set()
            for id_val in iduri_cerute:
                if id_val not in vazute:
                    vazute.add(id_val)
                    iduri_unice.append(id_val)
            iduri_cerute = iduri_unice

        accesari_dupa_id = {acc.id: acc for acc in ISTORIC_ACCESARI}
        accesari_de_afisat = [
            accesari_dupa_id[id_val]
            for id_val in iduri_cerute
            if id_val in accesari_dupa_id
        ]
    elif param_ultimele is not None:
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

    sectiune_nr_accesari = ""
    if param_accesari == "nr":
        sectiune_nr_accesari = f"""
            <section>
                <h2>Număr total de accesări</h2>
                <p>Numar accesari de la pornirea serverului: {len(ISTORIC_ACCESARI)}</p>
            </section>
        """

    sectiune_detalii_accesari = ""
    if param_accesari == "detalii":
        elemente_detalii = []
        for acc in accesari_de_afisat:
            dt = getattr(acc, "data", None)
            if dt is not None:
                try:
                    data_text = formataza_data_ro(dt, "%d.%m.%Y")
                except Exception:
                    data_text = dt.strftime("%d.%m.%Y")
                ora_text = dt.strftime("%H:%M:%S")
                elemente_detalii.append(f"<li>Data: {data_text}, Ora: {ora_text}</li>")
            else:
                elemente_detalii.append(f"<li>{acc}</li>")
        sectiune_detalii_accesari = f"""
            <section>
                <h2>Detalii accesări (data și ora)</h2>
                <ul>
                    {"".join(elemente_detalii)}
                </ul>
            </section>
        """

    nume_parametri = list(request.GET.keys())
    nr_parametri = len(nume_parametri)
    text_nume_parametri = ", ".join(nume_parametri) if nume_parametri else "niciunul"
    sectiune_parametri = f"""
        <section>
            <h2>Parametri</h2>
            <p>Număr parametri primiți: {nr_parametri}</p>
            <p>Nume parametri: {text_nume_parametri}</p>
        </section>
    """
    
    param_tabel = request.GET.get("tabel") #lab 2, ex 4 - tabel
    sectiune_tabel_accesari = ""

    if param_tabel is not None:
        mapare_proprietati = {
            "id": ("ID", "id", False),
            "ip": ("IP", "ip_client", False),
            "ip_client": ("IP", "ip_client", False),
            "url": ("URL", "string_url", True),
            "string_url": ("URL", "string_url", True),
            "pagina": ("Pagină", "pagina", True),
            "data": ("Data", "calculeaza_data", True),
            "calculeaza_data": ("Data", "calculeaza_data", True),
            "parametri": ("Parametri", "lista_parametri", True),
            "lista_parametri": ("Parametri", "lista_parametri", True),
        }
        toate_coloanele = ["id", "ip", "url", "pagina", "data", "parametri"]

        if param_tabel.strip().lower() == "tot":
            coloane_cerute = toate_coloanele
        else:
            coloane_cerute = [
                col.strip().lower()
                for col in param_tabel.split(",")
                if col.strip()
            ]
            coloane_invalide = [c for c in coloane_cerute if c not in mapare_proprietati]
            if coloane_invalide:
                return HttpResponse(
                    f"Eroare: proprietati invalide in parametrul 'tabel': {', '.join(coloane_invalide)}.",
                    status=400,
                )

        antet_tabel = "".join(
            f"<th>{mapare_proprietati[col][0]}</th>" for col in coloane_cerute
        )
        randuri_tabel = []
        for acc in accesari_de_afisat:
            celule = []
            for col in coloane_cerute:
                _, attr_name, este_metoda = mapare_proprietati[col]
                valoare = getattr(acc, attr_name, "")
                if este_metoda and callable(valoare):
                    valoare = valoare()
                celule.append(f"<td>{valoare}</td>")
            randuri_tabel.append(f"<tr>{''.join(celule)}</tr>")

        sectiune_tabel_accesari = f"""
            <section>
                <h2>Tabel accesări</h2>
                <table border="1" cellpadding="6" cellspacing="0">
                    <thead>
                        <tr>{antet_tabel}</tr>
                    </thead>
                    <tbody>
                        {"".join(randuri_tabel)}
                    </tbody>
                </table>
            </section>
        """
    elemente_lista = "".join(f"<li>{acc}</li>" for acc in accesari_de_afisat)
    html_eroare = f"<p><strong>{mesaj_eroare}</strong></p>" if mesaj_eroare else ""

# lab 2, pct 5
    if ISTORIC_ACCESARI:
        contor_pagini = Counter(acc.pagina() for acc in ISTORIC_ACCESARI)
        min_count = min(contor_pagini.values())
        max_count = max(contor_pagini.values())
        pagini_min = ", ".join(f"{p} ({c})" for p, c in contor_pagini.items() if c == min_count)
        pagini_max = ", ".join(f"{p} ({c})" for p, c in contor_pagini.items() if c == max_count)
        sectiune_statistici_pagini = f"""
            <section>
                <h2>Statistici pagini</h2>
                <p>Cea mai puțin accesată pagină: {pagini_min}</p>
                <p>Cea mai mult accesată pagină: {pagini_max}</p>
            </section>
        """
    else:
        sectiune_statistici_pagini = """
            <section>
                <h2>Statistici pagini</h2>
                <p>Nu există accesări înregistrate.</p>
            </section>
        """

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
            {sectiune_nr_accesari}
            {sectiune_detalii_accesari}
            {sectiune_parametri}
            {sectiune_tabel_accesari}
            {sectiune_statistici_pagini}
        </body>
    </html>
    """
    return HttpResponse(html_content)