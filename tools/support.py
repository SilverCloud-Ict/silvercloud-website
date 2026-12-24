# Support (met Actuele storingen) en Vacatures, inhoud overgenomen van silvercloudcomputing.nl.
import html

# ---- Storingen -------------------------------------------------------------
# Actieve storing melden: vul ACTUEEL met één of meer blokken (zelfde opbouw als OPGELOST),
# draai python3 tools/build.py en zet de wijziging op main. Leeg = geen actuele storingen.
# Opbouw: (titel, datum, [alinea's]). Een regel die begint met '- ' wordt een opsomming.
ACTUEEL = []

XELION = ['Op dit moment is er een storing gaande bij met als gevolg dat de dienst Zakelijke telefonie – Xelion niet naar behoren werkt.',
          'Onze engineers zijn in gesprek met de leverancier om het probleem te onderzoeken.']
TRUNKS = ['Op dit moment kampt onze leverancier van de trunks met een storing. Deze storing heeft betrekking op de (Xelion) telefonie.',
          'De Xelionservers zijn actief, maar de achterliggende trunks zijn onbereikbaar.']

OPGELOST = [
 ('Storing Xelion zakelijk telefonie; gevolg er waren geen externe gesprekken mogelijk', '30-09-2026', XELION + [
  'Starttijd storing: 14:34',
  'Statusupdate 14:40: De trunkprovider geeft aan de er sprake is van storing op het centrale glasvezelpunt in Amsterdam met als gevolg dat de trunks zich niet kunnen registreren.',
  'Statusupdate 6:12: De glasvezelstoring is nog niet verholpen. Daarom heeft de trunkprovider gekozen om de server te restoren naar een andere server. De database was om 6:00u vanochtend succesvol gerestored. Aansluitend dienen er nog een aantal stappen genomen te worden om de configuratie aan te passen. Verwachting is nog een downtime van 2 a 3 uur.',
  'Statusupdate 9:19: De servers zijn aan het SIP-cluster toegevoegd, maar er worden nog netwerkproblemen ervaren. Er is een back-up gemaakt van de netwerk configuratie gemaakt van de SIP-server, waarmee de wijzigingen kunnen worden aangebracht. Zodra het netwerkissue is opgelost, zullen de diensten weer beschikbaar worden.',
  'Statusupdate 10:19: Er is nog geen formele afmelding vanuit de trunkprovider, maar wij zien weer dat de trunks beschikbaar is. Doordat het nog niet is afgemeld, kunnen we niet met zekerheid aangeven dat de dienst stabiel is.']),
 ('Storing Xelion zakelijk telefonie; gevolg er waren geen externe gesprekken mogelijk', '20-02-2024', XELION + [
  'Starttijd storing: 08:15u',
  'Statusupdate 08:51: De trunkprovider geeft aan de er sprake is van IP-blokkade, waardoor de telefonie-trunks zich niet kunnen registreren.',
  'Statusupdate 08:54: Trunkaccounts melden zich weer aan. Getest en probleem is verholpen.',
  'Statusupdate 08:56: Helaas is de IP-reeks wederom geblokkeerd. Er is wederom contact met de trunkprovider.',
  'Statusupdate 09:24: Laatste half uur werkte de dienst al wel weer naar behoren, maar in de portalen leek het zich nog niet goed te registreren. Ondertussen is dit in de portalen ook opgelost. Storing is hierbij afgerond.']),
 ('Storing Xelion zakelijke telefonie; gevolg gesprekken niet altijd mogelijk', '12-12-2024', XELION + [
  'Omdat wij zelf ook gebruik maken van deze trunkprovider, zijn wij momenteel telefonisch niet bereikbaar.',
  'Starttijd storing: 11:15u',
  'Statusupdate 11:51: Het is een gegeven dat niet alle gesprekken niet werken. Daarnaast constateren wij ook dat mobiel naar mobiel (dus buiten het VoIP platform) ook in sommige gevallen problemen geeft. Hierdoor vermoeden wij dat het probleem zich buiten het platform bevind. Uiteraard zijn wij nog aan het onderzoeken.',
  'Statusupdate 12:08: Een centraal datacenter in Nederland is instabiel. Daar komt veel verkeer samen. Hierdoor zijn de gesprekken niet stabiel. Gespreksverkeer is ondertussen omgeleid door de trunkprovider. Op dit moment zijn we in gesprek met de andere leveranciers of zij ook het verkeer kunnen omleiden.',
  'Statusupdate 12:21: Getest en door diverse klanten bevestigd gekregen dat alle diensten weer naar behoren werken.',
  'Statusupdate 15:08: Helaas zijn er weer diverse verstoringen geconstateerd in de gesprekken. Wij zijn opnieuw in gesprek met de betreffende leveranciers.',
  'Statusupdate 15:38: Er was sprake van een korte netwerkonderbreking op AM3 / Equinix in één van de datacenters in Amsterdam. Het verkeer is middels via een back-up route geleidt. De netwerkonderbrekingen blijkt een voortvloeisel te zijn van een kabelbreuk waar aan gewerkt wordt.']),
 ('Storing trunkprovider; gevolg spraak kan wegvallen', '09-02-2024', [
  'Op dit moment is er een storing gaande bij onze trunkprovider met als gevolg dat de dienst Zakelijke telefonie – Xelion niet naar behoren werkt.',
  'Gevolg is met name dat er gesprekken zijn waarbij er niet altijd beide kanten spraak is. Bij een volgend gesprek kan dit wel weer het geval zijn.',
  'Leverancier is op de hoogte en heeft te kennen gegeven dat zij werken aan een oplossing.',
  'De storing heeft landelijk invloed voor iedereen die gebruik maakt van betreffende trunkprovider.',
  'Omdat wij zelf ook gebruik maken van deze trunkprovider, zijn wij momenteel telefonisch niet bereikbaar.',
  'Starttijd storing: 11:25u']),
 ('Storing trunkprovider; gevolg geen telefonie', '18-11-2023', [
  'Op dit moment is er een storing gaande bij onze trunkprovider met als gevolg dat het niet mogelijk is om gebruik te maken van de dienst Zakelijke telefonie – Xelion.',
  'Leverancier is op de hoogte en heeft te kennen gegeven dat zij werken aan een oplossing. Het storing lijkt voor te komen uit een knooppunt in Amsterdam dat niet naar behoren werkt. Omdat wij zelf ook gebruik maken van deze trunkprovider, zijn wij momenteel telefonisch niet bereikbaar.',
  'Starttijd storing: 10:49u']),
 ('Storing webversie Outlook en Teams', '06-06-2023', [
  'Op dit moment is er een storing gaande bij Microsoft met als gevolg dat het niet mogelijk is om gebruik te maken van de webversie van Outlook en Teams.',
  'Indien u een lokale Outlook op uw pc hebt geïnstalleerd, kunt u deze wel gebruiken.',
  'Microsoft is op de hoogte en heeft te kennen gegeven dat zij werken aan een oplossing.',
  'Starttijd storing: 10:08u', 'Gevolgen storing Teams:',
  '- Users may have difficulties scheduling meetings and/or live events', '- Users may have trouble loading people profile cards',
  '- Users may have issues loading file lists', '- Users may not be able to create new teams & channels', '- Users may not be able to install apps',
  '- Users may have trouble issuing searches', '- Users may see delays in admin policy changes taking effect',
  '- Users might see errors when using messaging extensions', '- Users may not see up to date Presence information',
  '- Teams Graph APIs may be impacted', '- Assignments tab in Teams may not load', '- Teams Admin Center functionalities may not perform as expected']),
 ('Storing trunkprovider; gevolg geen telefonie', '13-05-2023', [
  'Op dit moment is er een storing gaande bij onze trunkprovider met als gevolg dat het niet mogelijk is om gebruik te maken van de dienst Zakelijke telefonie – Xelion.',
  'Leverancier is op de hoogte en heeft te kennen gegeven dat zij werken aan een oplossing.',
  'Omdat wij zelf ook gebruik maken van deze trunkprovider, zijn wij momenteel telefonisch niet bereikbaar.',
  'Starttijd storing: 18:28u', 'Eindtijd storing: 19:42u',
  'Oplossing: Glasvezelkabel waar het trunkverkeer over heen ging was defect. Trunkverkeer omgezet naar een back-up route. In de nacht is vervolgens de glasvezelkabel gerepareerd en is het verkeer weer teruggeschakeld naar de gewone route.']),
 ('Storing inkomende e-mail', '29-09-2022', [
  'Op dit moment is er een storing gaande met de inkomende e-mail. Hierdoor komt de inkomende e-mail vertraagd binnen.',
  'De reden hiervan is dat het spamfilter de e-mails niet doorlaat.',
  'Onze engineers zijn in gesprek met de leverancier en zorgen dat de e-mails handmatig worden doorgezet.',
  'Starttijd storing: 8:07u', 'Eindtijd storing: 13:12u',
  'Oplossing: De Scan Engine werkte niet meer na een update waardoor de mail niet doorliep. Update uitgevoerd door softwareleverancier. Probleem is hiermee verholpen.']),
 ('Storing trunks (Xelion-telefonie)', '06-09-2022', TRUNKS + [
  'De leverancier is een onderzoek gestart en hebben tot op heden geconstateerd dat het datacentrum in Amsterdam het verkeer niet doorlaat.',
  'De leverancier tracht dit zo spoedig mogelijk op te lossen.', 'Starttijd storing: 08:33u', 'Eindtijd storing: 09:01']),
 ('Storing trunks (Xelion-telefonie)', '07-03-2022', TRUNKS + [
  'De leverancier is een onderzoek gestart en trachten dit zo spoedig mogelijk op te lossen.', 'Starttijd storing: 15:44u', 'Eindtijd storing: 16:15u']),
 ('Storing trunks (Xelion-telefonie)', '07-03-2022', TRUNKS + [
  'De leverancier is een onderzoek gestart en trachten dit zo spoedig mogelijk op te lossen.', 'Starttijd storing: 10:10u', 'Eindtijd storing: 11:22u']),
]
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
VAC = 'vacatures/administratief-logistiek-medewerker'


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
  <div class="card"><span class="small muted">10 maart 2026</span><h2><a href="{r}{VAC}/" style="color:inherit;text-decoration:none">Administratief &amp; Logistiek Medewerker</a></h2>
    <p>Ben jij een organisatorisch talent dat energie krijgt van structuur, klantcontact en logistiek? Bij SilverCloud zoeken wij een Administratief &amp; Logistiek Medewerker (voor 32 uur per week) die zorgt dat onze serviceprocessen soepel verlopen.</p>
    <a class="btn-link" href="{r}{VAC}/">Lees meer</a></div>
</div></section>
''', nav='vacatures')

    r = '../../'
    page(VAC, 'Vacature: Administratief &amp; Logistiek Medewerker – SilverCloud', 'SilverCloud zoekt een Administratief &amp; Logistiek Medewerker voor 32 uur per week.', f'''
<section class="hero" style="padding-bottom:0"><div class="container narrow">
  <p class="small"><a href="{r}vacatures/">← Alle vacatures</a></p>
  <h1 style="margin:16px 0">Vacature: Administratief &amp; Logistiek Medewerker</h1>
  <div class="tags-row"><span class="badge">32 uur per week</span><span class="badge">Geplaatst op 10 maart 2026</span></div>
</div></section>
<section class="section"><div class="container narrow prose">
  <p><strong>Ben jij een organisatorisch talent dat energie krijgt van structuur, klantcontact en logistiek?</strong></p>
  <p>Bij SilverCloud zoeken wij een Administratief &amp; Logistiek Medewerker (voor 32 uur per week) die zorgt dat onze serviceprocessen soepel verlopen. In deze rol ben jij een belangrijke schakel tussen onze klanten, engineers en leveranciers. Jij zorgt ervoor dat serviceverzoeken goed worden geregistreerd, opgevolgd en dat onze logistieke processen perfect georganiseerd zijn.</p>
  <h2>Over SilverCloud</h2>
  <p>SilverCloud is de ICT-partner voor het MKB en de zorg. Wij helpen organisaties met het ontwerpen, beheren en optimaliseren van moderne IT-omgevingen. Onze dienstverlening richt zich op moderne werkplekken, veilige en betrouwbare netwerken, professionele helpdesk support en innovatieve realtime lokalisatie-oplossingen voor de zorg.</p>
  <h2>Wat ga je doen?</h2>
  <p>In deze rol ben jij verantwoordelijk voor zowel administratieve als logistieke werkzaamheden binnen onze organisatie. Je werkzaamheden bestaan onder andere uit:</p>
  {_li(['Het aannemen van servicecalls en serviceverzoeken van klanten.', 'Het registreren en administreren van meldingen en producten.', 'Het doorzetten en plannen van werkzaamheden voor onze engineers.', 'Het bewaken van de voortgang van serviceverzoeken en terugkoppeling naar klanten.', 'Het coördineren van logistieke processen binnen de organisatie.', 'Het ontvangen en verwerken van leveringen van leveranciers.', 'Het voorbereiden en versturen van apparatuur naar klanten.', 'Het beheren van voorraden en het ondersteunen bij bestellingen.', 'Het inboeken van inkoopfacturen.', 'Het onderhouden van CRM-gegevens.'])}
  <h2>Wie ben jij?</h2>
  {_li(['Goede administratieve en organisatorische vaardigheden.', 'Je werkt nauwkeurig en gestructureerd.', 'Je bent communicatief sterk en klantgericht.', 'Affiniteit met logistiek, planning en administratie.', 'Je kunt goed schakelen tussen verschillende werkzaamheden.', 'Basiskennis van IT of technische omgevingen is een pré.', 'Een afgeronde MBO-opleiding, bij voorkeur in administratie, logistiek of een vergelijkbare richting.'])}
  <h2>Wat bieden wij?</h2>
  {_li(['<strong>Aantrekkelijke arbeidsvoorwaarden:</strong> een marktconform salaris, afhankelijk van ervaring.', '<strong>Secundaire voordelen:</strong> 25 vakantiedagen, een goede pensioenregeling, laptop van de zaak, gezamenlijke lunch en volop ruimte voor persoonlijke ontwikkeling.', '<strong>Een afwisselende functie met ruimte voor groei:</strong> eigenaarschap, verantwoordelijkheid en persoonlijke ontwikkeling zijn kernwoorden voor de functie.', '<strong>Een fijne werksfeer die bestaat uit vrijheid en waardering:</strong> bij SilverCloud word je gezien als persoon, niet als nummer. We bieden veel vrijheid en stemmen samen het ideale arbeidsvoorwaardenpakket af.'])}
  <p style="margin-top:1.4em">Bij SilverCloud werken we aan de toekomst van technologie voor MKB en de Zorg. Ben jij er klaar voor om samen met ons die toekomst vorm te geven? Solliciteer nu en maak deel uit van ons enthousiaste en gedreven team!</p>
  <h2>Interesse?</h2>
  <p>Klinkt dit als de uitdaging waar je naar op zoek bent? Solliciteer dan nu en help ons team om de administratie op rolletjes te laten lopen! Je kan je motivatie sturen naar <a href="mailto:hr@silvercloud.nl">hr@silvercloud.nl</a>.</p>
  <p><a class="btn btn-primary" href="mailto:hr@silvercloud.nl?subject=Sollicitatie%20Administratief%20%26%20Logistiek%20Medewerker">Solliciteer per e-mail</a></p>
</div></section>
''', nav='vacatures')
