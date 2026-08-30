# Integratie Reolink Videodeurbel in Synology Surveillance Station

Deze handleiding beschrijft de stappen voor het correct koppelen van de Reolink Video Doorbell (PoE/Wifi) aan Synology Surveillance Station. Het doel is om **24/7 continu op te nemen** op de NAS, terwijl **slimme gebeurtenissen** (zoals persoonsdetectie) correct gemarkeerd worden op de tijdlijn.

---

## 🛠️ Voorwaarden & Voorbereiding

Voordat de deurbel wordt toegevoegd aan de NAS, moeten de juiste netwerkpoorten handmatig worden opengezet in de deurbel zelf.

1. Open de **Reolink Client** (Windows/Mac) of de mobiele app.
2. Ga naar de instellingen van de deurbel en navigeer naar:  
   `Apparaatinstellingen` > `Netwerk` > `Geavanceerd` > `Serverinstellingen` (Server Settings).
3. Schakel de volgende protocollen expliciet **IN**:
   - **ONVIF** (Poort 8000)
   - **RTSP** (Poort 554)
   - **HTTP** (Poort 80) / **HTTPS** (Poort 443)
4. Klik op **Opslaan**.
5. Zorg dat de deurbel een **statisch IP-adres** heeft gekregen.

!!! warning "Belangrijk: API Poorten"
Als deze poorten niet openstaan, kan Synology Surveillance Station de camera niet vinden of werkt de communicatie voor slimme gebeurtenissen niet.

---

## 1. Camera Handmatig Toevoegen (Niet als ONVIF)

Voeg de camera specifiek toe onder het merk _Reolink_. Een algemene ONVIF-koppeling blokkeert vaak de geavanceerde AI-functies van de deurbel.

1. Log in op **Synology Surveillance Station**.
2. Open de app **IP-camera** en klik op **Toevoegen**.
3. Kies voor **Handmatig toevoegen** en vul de gegevens in:
   - **Naam:** Bijv. `Deurbel Voordeur`
   - **Merk:** Selecteer `Reolink`
   - **Cameramodel:** Selecteer `Reolink Video Doorbell` (PoE of Wifi)
   - **IP-adres:** Vul het statische IP-adres van de deurbel in
   - **Poort:** `80` (HTTP)
4. Voer de gebruikersnaam en het wachtwoord van de deurbel in en klik op **Verbinding testen**.
5. Zodra het statusicoon groen kleurt, klik je op **Volgende** en voltooi je de wizard.

---

## 2. Slimme Detectiebron Instellen

Om te zorgen dat de deurbel zelf de detectie uitvoert (wat nauwkeuriger is en CPU-kracht op de NAS bespaart), koppelen we de detectiebron aan het apparaat.

1. Selecteer de deurbel in de lijst en klik op **Bewerken**.
2. Navigeer naar **Gebeurtenisdetectie** > **Beweging**.
3. Wijzig de _Bron van detectiealgoritme_ naar **Door camera**.
4. Vink de optie **Originele camera-instellingen behouden** aan.

---

## 3. Geavanceerde Gebeurtenissen Activeren

Surveillance Station moet de AI-triggers van Reolink (zoals personen) accepteren als geldige gebeurtenis.

1. Ga binnen de camera-instellingen naar het tabblad **Geavanceerde gebeurtenis** (of _Slimme detectie_).
2. Selecteer de optie **Persoonsdetectie** (en eventueel _Bezoekersdetectie_ / _Deurbelknop_ indien beschikbaar).
3. Vink de volgende twee opties aan:
   - [x] **Inschakelen op Surveillance Station**
   - [x] **Bewegingsgebeurtenis activeren**
4. Klik op **Opslaan**.

---

## 4. Opnameschema Aanpassen (Continu + Gebeurtenis)

Omdat de camera op continu opnemen staat, moet het opnameschema zo worden ingericht dat de gebeurtenissen in de tijdlijn als markering over de continue opname heen worden gelegd.

1. Ga binnen de camera-instellingen naar **Opname-instellingen** > **Schema**.
2. Selecteer de optie **Aangepast** (Customized) aan de rechterzijde.
3. Combineer de volgende twee modi in de dropdown-menu's:
   - **Continu**
   - **Slimme detectie** (of _Beweging_)
4. Selecteer deze gecombineerde modus en sleep deze over de volledige rastertijd (24 uur per dag, 7 dagen per week) zodat de tijdsbalken deze specifieke kleur aannemen.
5. Klik op **Opslaan**.

---

## 👁️ Resultaat & Verificatie

- **Tijdlijn:** Open de **Monitor Hub** (of _Monitor Center_) in Surveillance Station of de **DS cam** app op je smartphone.
- **Markeringen:** De opnametijdlijn kleurt nu standaard grijs (continu). Zodra er iemand aanloopt, verschijnt er een **gekleurde indicator** (groen/blauw) op de balk.
- **Navigatie:** Je kunt nu via de knoppen _'Volgende gebeurtenis'_ direct naar de specifieke bewegingsmomenten springen zonder uren aan beeldmateriaal handmatig door te hoeven spoelen.
