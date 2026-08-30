# 3D-Ontwerp Software voor Linux Mint

Dit document beschrijft de keuze voor de 3D CAD-ontwerpsoftware binnen dit project en bevat de installatie- en configuratie-instructies voor Linux Mint.

## Inleiding: Waarom Onshape in plaats van Autodesk Fusion?

Aanvankelijk was het doel om **Autodesk Fusion** (voorheen Fusion 360) te gebruiken vanwege de populariteit onder 3D-print-hobbyisten. Na uitgebreid testen op Linux Mint is er echter definitief gekozen voor **Onshape**.

Hier zijn de belangrijkste redenen voor deze beslissing:

1. **Actieve Linux-blokkade door Autodesk:** Autodesk biedt geen native Linux-ondersteuning. Bovendien blokkeert Autodesk actief netwerkverbindingen en inlogpogingen (via de _User Agent_ en licentiebeveiliging) zodra de software merkt dat het via een emulatielaag zoals Wine of Bottles op Linux draait.
2. **Geen installatie- of compatibiliteitsproblemen:** Waar Fusion continu crasht op ontbrekende Windows-bibliotheken (zoals DirectX- en .NET-frameworks), draait Onshape als een _SaaS_-applicatie (Software as a Service) volledig in de internetbrowser.
3. **Cloud-rekenkracht vs. Hardware-bottleneck:** Fusion via een Virtuele Machine (VirtualBox) draaien zorgt voor enorme grafische haperingen op systemen met geïntegreerde videokaarten (zoals Intel Iris Xe). Onshape voert zware 3D-berekeningen uit op krachtige cloudservers, waardoor de interface op Linux Mint vloeiend en stabiel presteert.
4. **Intuïtieve leercurve:** Onshape is ontworpen door oud-makers van SolidWorks. Het gebruikt exact dezelfde parametrische ontwerpfilosofie als Fusion (Sketches, Extrudes, Constraints), maar heeft een modernere en stabielere interface met een uitgebreid, gratis leertraject voor hobbyisten.
5. **Kosten:** Net als Fusion is Onshape volledig gratis voor niet-commercieel hobbygebruik via het _Onshape Personal Plan_.

---

## Installatie- en configuratiehandleiding

Volg deze stappen om Onshape optimaal in te richten op Linux Mint als een zelfstandige desktopprogramma (Web-app) via Firefox.

### Stap 1: Account aanmaken

1. Ga naar de **[Onshape Free Personal Plan pagina](https://onshape.com)**.
2. Klik op **Get Started**.
3. Vul de gegevens in. Kies bij het type gebruiker voor **Hobbyist / Maker**.
4. _Privacy-tip:_ Het opgeven van een echt telefoonnummer is niet vereist voor sms-verificatie; een fictief nummer (bijv. `0612345678`) volstaat.
5. Activeer het account via de ontvangen bevestigingsmail.

### Stap 2: WebGL (Hardwareversnelling) inschakelen in Firefox

Om te zorgen dat 3D-modellen vloeiend renderen, moet Firefox toestemming krijgen om de grafische kaart volledig te gebruiken:

1. Open een nieuw tabblad in Firefox en typ in de adresbalk: `about:config`.
2. Accepteer de risicowaarschuwing.
3. Zoek naar de parameter: `webgl.force-enabled`.
4. Wijzig de waarde van `false` naar **`true`** via de wisselknop aan de rechterkant.
5. Start Firefox opnieuw op.

### Stap 3: Regionale standaarden instellen (Metriek stelsel)

Bij de eerste keer inloggen vraagt Onshape om de standaardeenheden. Stel deze als volgt in voor aansluiting bij de Nederlandse 3D-printstandaarden:

- **Length:** Millimeter (mm)
- **Mass:** Gram (g)
- **Density:** Gram per cubic centimeter (g/cm³)
- **Force:** Newton (N)
- **Mouse Controls:** Onshape (Standaard)

### Stap 4: Zelfstandige Web-app aanmaken in Linux Mint

Om Onshape los van de browser te draaien met een eigen icoon in de werkbalk:

1. Download eerst handmatig een officieel Onshape PNG-logo van internet en sla dit op in de map `Afbeeldingen`.
2. Open het Linux Mint startmenu en start het programma **Web-apps** (of _Webtoepassingen_).
3. Klik op het **+ (plus-icoon)** onderaan en vul het formulier in:
   - **Naam:** `Onshape`
   - **Adres (URL):** `https://onshape.com`
   - **Pictogram:** Klik op het icoon, kies **Verkennen (Browse)**, navigeer naar de gedownloade PNG-afbeelding en selecteer deze.
   - **Browser:** Firefox (of Google Chrome).
4. Klik op **Ok**.
5. Open het Linux Mint startmenu, zoek naar _Onshape_, klik er met de rechtermuisknop op en kies **Toevoegen aan paneel** (Add to panel).

De software start nu rechtstreeks vanuit de werkbalk op in een dedicated, strak venster zonder browserbalken.
