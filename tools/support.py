# Support (met Actuele storingen) en Vacatures, inhoud overgenomen van silvercloudcomputing.nl.
import html

# ---- Storingen -------------------------------------------------------------
# Actieve storing melden: vul ACTUEEL met één of meer blokken (zelfde opbouw als OPGELOST),
# draai python3 tools/build.py en zet de wijziging op main. Leeg = geen actuele storingen.
# Opbouw: (titel, datum, [alinea's]). Een regel die begint met '- ' wordt een opsomming.
ACTUEEL = []

XELION = ['Op dit moment is er een storing gaande bij met als gevolg dat de dienst Zakelijke telefonie – Xelion niet naar behoren werkt.',
          'Onze engineers zijn in gesprek met de leverancier om het probleem te onderzoeken.']
OPGELOST = [
 ('Storing Xelion zakelijk telefonie; gevolg er waren geen externe gesprekken mogelijk', '30-09-2026', XELION + [
  'Starttijd storing: 14:34',
  'Statusupdate 14:40: De trunkprovider geeft aan de er sprake is van storing op het centrale glasvezelpunt in Amsterdam met als gevolg dat de trunks zich niet kunnen registreren.',
  'Statusupdate 6:12: De glasvezelstoring is nog niet verholpen. Daarom heeft de trunkprovider gekozen om de server te restoren naar een andere server. De database was om 6:00u vanochtend succesvol gerestored. Aansluitend dienen er nog een aantal stappen genomen te worden om de configuratie aan te passen. Verwachting is nog een downtime van 2 a 3 uur.',
  'Statusupdate 9:19: De servers zijn aan het SIP-cluster toegevoegd, maar er worden nog netwerkproblemen ervaren. Er is een back-up gemaakt van de netwerk configuratie gemaakt van de SIP-server, waarmee de wijzigingen kunnen worden aangebracht. Zodra het netwerkissue is opgelost, zullen de diensten weer beschikbaar worden.',
  'Statusupdate 10:19: Er is nog geen formele afmelding vanuit de trunkprovider, maar wij zien weer dat de trunks beschikbaar is. Doordat het nog niet is afgemeld, kunnen we niet met zekerheid aangeven dat de dienst stabiel is.']),
]
# Nieuwste storing bovenaan.
OPGELOST.sort(key=lambda s: s[1].split('-')[::-1], reverse=True)
LABELS = ('Statusupdate', 'Starttijd', 'Eindtijd', 'Oplossing', 'Gevolgen')


def _inhoud(regels):
    uit, lijst = [], []
    def sluit():
        if lijst:
            uit.append('<ul>' + ''.join(f'<li>{x}</li>' for x in lijst) + '</ul>')
            lijst.clear()
    for t in regels:
        if t.startswith('- '):
            lijst.append(html.escape(t[2:]))
            continue
        sluit()
        if t.startswith(LABELS):
            kop, sep, rest = t.partition(': ')
            uit.append(f'<p><strong>{html.escape(kop + sep.strip())}</strong> {html.escape(rest)}</p>')
        else:
            uit.append(f'<p>{html.escape(t)}</p>')
    sluit()
    return ''.join(uit)


def _storing(s, open_=False):
    titel, datum, regels = s
    return f'<details class="storing"{" open" if open_ else ""}><summary><span>{html.escape(titel)}<small>{datum}</small></span></summary>{_inhoud(regels)}</details>'


def _li(items):
    return '<ul class="checklist">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


# ---- Vacatures -------------------------------------------------------------
VAC = 'vacatures/netwerk-engineer'


def build(page, icon):
    r = '../'
    page('support', 'Support – SilverCloud', 'Support van SilverCloud Computing: mail of bel onze helpdesk, bekijk actuele storingen of download TeamViewer.', f'''
<section class="hero"><div class="container narrow">
  <span class="badge">SilverCloud Computing</span>
  <h1 class="display" style="margin:16px 0">Support</h1>
  <p class="lead">SilverCloud Computing is een groot voorstander van transparantie. Alle informatie die SilverCloud Computing heeft over uw IT-omgeving is toegankelijk voor u. Niet middels een reguliere per definitie achterhaalde rapportageformulier. Wij doen dit door u online toegang te verlenen tot het online SilverCloud Computing portaal voor het bekijken van uw specifieke omgeving.</p>
</div></section>
<section class="section mist"><div class="container grid-3">
  <div class="card">{icon('helpdesk')}<h2 style="font-size:24px">Heeft u support vragen?</h2><p>Ons supportteam staat voor u klaar!</p>
    <p>Mail: <a href="mailto:helpdesk@silvercloudcomputing.nl" style="overflow-wrap:anywhere">helpdesk@silvercloudcomputing.nl</a><br>Bel: <a href="tel:+31882560058">088 256 00 58</a></p></div>
  <div class="card">{icon('werkplek')}<h2 style="font-size:24px">TeamViewer</h2><p>Een tool om bij supportvragen de computer te delen. (Alleen op verzoek van de SilverCloud Computing helpdesk)</p>
    <p style="margin-top:auto"><a class="btn btn-primary" href="https://get.teamviewer.com/q4t4yt6" target="_blank" rel="noopener">Download TeamViewer</a></p></div>
  <div class="card">{icon('bel')}<h2 style="font-size:24px">Actuele storingen</h2><p>{'Er is op dit moment een storing.' if ACTUEEL else 'Op dit moment zijn er geen actuele storingen.'}</p>
    <a class="btn-link" href="{r}support/actuele-storingen/">Bekijk het storingsoverzicht</a></div>
</div></section>
''', label='computing', nav='support', sub='support')

    r = '../../'
    nu = ''.join(_storing(s, True) for s in ACTUEEL) if ACTUEEL else '<p class="lead" style="margin:0">Op dit moment zijn er geen actuele storingen.</p>'
    page('support/actuele-storingen', 'Actuele storingen – SilverCloud', 'Overzicht van actuele en opgeloste storingen bij SilverCloud Computing.', f'''
<section class="hero"><div class="container narrow">
  <span class="badge">Support</span>
  <h1 class="display" style="margin:16px 0">Actuele storingen</h1>
  <div class="lijn accent">{nu}</div>
</div></section>
<section class="section mist"><div class="container narrow">
  <h2 style="margin-bottom:16px">Opgeloste storingen</h2>
  {''.join(_storing(s) for s in OPGELOST)}
</div></section>
''', label='computing', nav='support', sub='storingen')

    r = '../'
    page('vacatures', 'Vacatures – SilverCloud', 'Actuele vacatures bij SilverCloud, ICT-partner voor het mkb en de zorg.', f'''
<section class="hero"><div class="container narrow">
  <span class="badge">Werken bij SilverCloud</span>
  <h1 class="display" style="margin:16px 0">Vacatures</h1>
  <p class="lead">Op deze pagina zie je alle actuele vacatures, staan er geen, dan zijn wij momenteel niet op zoek naar nieuw personeel.</p>
  <p><a class="btn btn-primary" href="tel:+31882560050">Bel ons direct</a></p>
</div></section>
<section class="section mist"><div class="container narrow">
  <div class="card"><h2><a href="{r}{VAC}/" style="color:inherit;text-decoration:none">Netwerk Engineer</a></h2>
    <p>Ben jij een Netwerk Engineer die graag wil werken aan verschillende en uitdagende netwerken? Heb jij de ambitie om je verder te ontwikkelen tot een ware netwerk-goeroe?</p>
    <a class="btn-link" href="{r}{VAC}/">Lees meer</a></div>
</div></section>
''', nav='vacatures')

    r = '../../'
    page(VAC, 'Vacature: Netwerk Engineer – SilverCloud', 'SilverCloud zoekt een Netwerk Engineer met passie voor netwerken en security.', f'''
<section class="hero" style="padding-bottom:0"><div class="container narrow">
  <p class="small"><a href="{r}vacatures/">← Alle vacatures</a></p>
  <h1 style="margin:16px 0">Vacature: Netwerk Engineer</h1>
  <div class="tags-row"><span class="badge">Vast dienstverband</span><span class="badge">HBO werk- en denkniveau</span></div>
</div></section>
<section class="section"><div class="container narrow prose">
  <p><strong>Ben jij een Netwerk Engineer die graag wil werken aan verschillende en uitdagende netwerken?</strong> Heb jij de ambitie om je verder te ontwikkelen tot een ware netwerk-goeroe? Ben je daarnaast zelfstandig, communicatief vaardig, flexibel en heb je een passie voor netwerken en de daarbij behorende security-eisen? Vind je IoT-oplossingen zoals track-and-trace en cloud-based IoT monitoring interessant? Dan zoeken wij jou!</p>
  <h2>De organisatie</h2>
  <p>SilverCloud is een bedrijf in de bloei van haar leven. SilverCloud bestaat uit SilverCloud Computing, die zich richt op het MKB en uit SilverCloud Zorg, die zich specifiek richt op de zorg. De twee slogans die we daarbij hanteren zijn: “Large enough to serve you, small enough to know you” en “Van werken met technologie in de zorg naar technologie die werkt voor de zorg”. Onze cultuur is open, ontspannen en we geloven in ‘samen sterk’. Daardoor is er ook alle ruimte om je eigen inbreng mee te nemen.</p>
  <h2>De functie</h2>
  <p>Als Netwerk Engineer bij deze organisatie werk je zelfstandig zowel op kantoor als op locatie bij klanten. Je helpt bij het ontwerpen, beheren en verbeteren van netwerken. Daarnaast geef je adviezen en ben je een sparringpartner voor het uitwerken van complexe vraagstukken. Je werkt in technisch uitdagende ICT-omgevingen met apparatuur en oplossingen van merken zoals Fortinet, Blyott en Docksters.</p>
  <p>Een greep van de werkzaamheden in deze functie zijn:</p>
  {_li(['Configureren en installeren van beveiligde netwerkoplossingen, zowel bedraad als wifi.', 'Realiseren van Real Time Lokalisatie oplossingen.', 'Adviseren van klanten over netwerk en IoT oplossingen.', 'Deelnemen aan uiteenlopende projecten en verbeterprojecten.', 'Coördineren van de uitrol van grotere netwerken en oplossingen.', 'Verhelpen en voorkomen van storingen in de gehele netwerkomgeving.', 'OnSite bezoeken van (grotere) klanten.', 'Analyseren van netwerkrapportages.', 'Configureren en realiseren van IoT-oplossingen bij diverse klanten.'])}
  <h2>Gevraagd profiel</h2>
  <p>Om in aanmerking te kunnen komen voor de bovenstaande functie zijn de volgende punten van belang:</p>
  {_li(['Je beschikt over aantoonbare kennis en ervaring van netwerkbeheer.', 'Je beschikt over een zeer goede en uitgebreide kennis van routing, switching, wireless, firewalls en security-oplossingen.', 'Je beschikt over goede presentatie skills en bent vaardig in het afgeven van technische adviezen.', 'Je bent bekend met diverse netwerk protocollen en hebt bij voorkeur kennis van Fortinet apparatuur.'])}
  <h3>Overige eisen aan deze functie</h3>
  {_li(['Je beschikt over HBO werk- en denkniveau.', 'Je hebt een zelfstandige en proactieve werkhouding en hebt minimaal 2 jaar aantoonbare werkervaring in een soortgelijke functie.', 'Je bent communicatief sterk en bent tevens een échte teamplayer.'])}
  <h2>Arbeidsvoorwaarden</h2>
  <p>De arbeidsvoorwaarden zijn hier erg goed. Een marktconform salaris (afhankelijk van ervaring), aangevuld met prima secundaire arbeidsvoorwaarden zoals ruimte voor een lease-auto, 25 vakantiedagen, pensioenregeling, laptop en smartphone, vrijdagmiddagborrel, gezamenlijk lunchen en veel ruimte voor persoonlijke ontwikkeling! Binnen onze organisatie word je niet gezien als nummer en bieden we enorm veel vrijheid en in samenspraak veel mogelijkheden omtrent jouw perfecte arbeidsvoorwaardenpakket!</p>
  <h2>Dienstverband</h2>
  <p>Vast</p>
  <h2>Interesse?</h2>
  <p>Ben je enthousiast geworden of heb je nog vragen? Neem dan contact met ons op via <a href="mailto:hr@silvercloud.nl">hr@silvercloud.nl</a>.</p>
  <p><a class="btn btn-primary" href="mailto:hr@silvercloud.nl?subject=Sollicitatie%20Netwerk%20Engineer">Solliciteer per e-mail</a></p>
</div></section>
''', nav='vacatures')
