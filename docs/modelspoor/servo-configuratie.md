# Servo's configureren via DCC-EX en PCA9685

Deze handleiding beschrijft hoe je wisselservo's aansluit en configureert met een **Arduino (DCC-EX COMMAND STATION)** en een **PCA9685 servo-driver**, om ze vervolgens te bedienen via **Rocrail**.

---

## 1. Basisconfiguratie via `mySetup.h`

Voordat de DCC-EX centrale servo's kan aansturen, moeten we de pinnen definiëren. Bij het flashen van de Arduino via de **EX-Installer** voegen we een specifiek configuratiebestand toe: `mySetup.h`.

DCC-EX herkent de PCA9685-boards (op I2C-adressen `0x40` en `0x41`) automatisch. De pinnen van de servo's worden gekoppeld vanaf pin `100`.

Gebruik de onderstaande structuur in je `mySetup.h` om de wissels (ServoTurnouts) aan te maken:

```cpp
// De DCC-EX software herkent je boards op 0x40 en 0x41 al bij het opstarten.
// Formaat: ServoTurnout::create(Rocrail_ID, Pin_op_het_board, Recht, Afbuig, Snelheid)

ServoTurnout::create(100, 100, 250, 400, 3); // Poort 0 op eerste board (0x40)
ServoTurnout::create(101, 101, 250, 400, 3); // Poort 1 op eerste board (0x40)
ServoTurnout::create(102, 102, 250, 400, 3);
```

De actuele setup staat op de nas in de map: `/Fred/modelspoor/EX-installer/setup-bestanden/wisselcentrale-1/mySetup.h`

---

## 2. Configuratiefile uploaden via EX-Installer

Volg deze stappen om het `mySetup.h` bestand samen met de DCC-EX firmware naar de Arduino te schrijven:

1. Sluit de Arduino via de USB-kabel aan op de computer.
2. Open de **EX-Installer** applicatie.
3. Selecteer het juiste type Arduino-board en de bijbehorende COM-poort.
4. Kies voor de optie **EX-CommandStation** en selecteer de gewenste firmware-versie (bij voorkeur de stabiele 'Production' versie).
5. Klik op de knop **Advanced Options** (Geavanceerde opties) in het installatiescherm.
6. Zoek naar de optie voor een aangepast configuratiebestand (**Custom Setup File** of **mySetup.h**).
7. Klik op **Browse** (Bladeren) en navigeer naar de map op de NAS:
   `\Fred\modelspoor\EX-installer\setup-bestanden\wisselcentrale-1\`
8. Selecteer het bestand `mySetup.h` en klik op openen.
9. Klik nu op **Compile and Upload** (of **Install**) om de firmware inclusief jouw wisselconfiguratie naar de Arduino te flashen.
10. Wacht tot de EX-Installer de melding geeft dat de upload succesvol is afgerond.

---

## 3. Koppelen in Rocrail

Wanneer de Arduino is opgestart, kunnen de wissels in Rocrail worden aangemaakt.

1. Voeg een nieuw wissel toe en open de **Eigenschappen**.
2. Ga naar het tabblad **Interface**.
3. Vul bij **Adres** het corresponderende ID in (bijvoorbeeld `100`).
4. Vink de optie **Accessoire** uit.
5. Vink de optie **Macro** aan.

Het wissel kan nu basisbewegingen maken via de interface van Rocrail.

## 4. Fijnafstelling via de Seriële Monitor

### Uitleg van het Servo Commando

Met het onderstaande commando stel je de servo-parameters in via de Seriële Monitor:

```text
<T 100 SERVO 100 410 205 3>
```

| Parameter | Betekenis             | Toelichting / Waarden                              |
| :-------- | :-------------------- | :------------------------------------------------- |
| **T**     | Wisselcommando        | Commando voor de DCC-EX centrale                   |
| **100**   | Unieke naam           | Advies: Maak dit gelijk aan het pinnummer          |
| **SERVO** | Type instelling       | Zodat de centrale weet dat het om een servo gaat   |
| **100**   | Pinnummer             | Het fysieke pinnummer op de PCA9685                |
| **410**   | Servo positie 1       | Afbuigende stand (waarde tussen 205 en 410)        |
| **205**   | Servo positie 0       | Rechtdoorgaande stand (waarde tussen 205 en 410)   |
| **3**     | Snelheid van de servo | Bepaalt de omlooptijd van de servo (zie hieronder) |

#### Snelheidsinstellingen (omlooptijd)

- `0` = Zonder vertraging
- `1` = 0,5 seconde
- `2` = 1 seconde
- `3` = 2 seconden
- `4` = Bounce (realistisch natrillen, ideaal voor armseinen)

De beginwaarden (`250` en `400`) in `mySetup.h` zijn schattingen. Om te voorkomen dat een servo het wisselmechaniek stukdraait, zoeken we de exacte eindposities handmatig op via de **Seriële Monitor van de Arduino IDE**.

!!! info "Verbinding instellen"
Open de Seriële Monitor in de Arduino IDE. Zorg dat de poortsnelheid rechtsonder exact staat ingesteld op **115200 baud**.

### Commando's sturen

Alle commando's in de monitor moeten verplicht tussen wiskundige haakjes (`<` en `>`) staan:

- **Controleer aangesloten boards**: Stuur `<h>` om de actieve PCA9685 drivers te verifiëren.
- **Middenstand opzoeken**: Stuur `<D SERVO 100 307 2>` om de servo naar het exacte midden (waarde 307) te sturen. Dit is het ideale moment om het wisselmechaniek fysiek te monteren.
- **Eindposities zoeken**:
  - Stuur stapsgewijs lagere of hogere waarden om de afbuigende stand te zoeken (bijv. `<D SERVO 100 265 2>`).
  - Doe hetzelfde voor de rechte stand (bijv. `<D SERVO 100 330 2>`).

### Testen en Opslaan

Wanneer je de juiste waarden hebt gevonden (bijvoorbeeld `265` en `330`), test je het wissel live via het `T`-commando:

- `<T 100 1>` (Wissel 100 naar stand afbuigend)
- `<T 100 0>` (Wissel 100 naar stand rechtdoor)

Sla de waarden in het geheugen van de Arduino op met het commando `<E>`.

---

## 5. Definitieve verwerking

De via de Seriële Monitor gevonden waarden zijn nu live opgeslagen, maar overschrijven bij een herstart van de Arduino. Om ze permanent te maken:

1. Open je `mySetup.h` bestand opnieuw op de PC.
2. Pas de regel aan met de exact gevonden waarden:
   ```cpp
   ServoTurnout::create(100, 100, 330, 265, 3);
   ```
3. Upload het bestand opnieuw met de **EX-Installer** naar de Arduino. Jouw servo's zijn nu definitief perfect afgesteld!

---

## 6. Video-instructie

Bekijk de volledige stappen uit deze handleiding live terug in deze video:

<iframe width="560" height="315" src="https://www.youtube.com/embed/HCg1SKTLdmQ?si=eM3ZJXJKtzUlr5AA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
