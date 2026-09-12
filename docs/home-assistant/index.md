# Home Assistant

## Inleiding

Home Assistant is het centrale platform voor de bediening en monitoring van de smart-home-installatie.

Via Home Assistant kunnen verschillende apparaten en systemen vanuit één centrale omgeving worden bediend. Daarnaast kunnen apparaten met elkaar worden gekoppeld en kunnen automatiseringen worden gemaakt.

---

## Huidige installatie

Home Assistant draait als **Home Assistant OS** in een virtuele machine op een **Synology DS220+ NAS** en is te bereiken via: <http://192.168.1.210:8123/>.

De huidige softwareversies zijn:

| Onderdeel          | Versie            |
| ------------------ | ----------------- |
| Installatiemethode | Home Assistant OS |
| Core               | 2026.8.1          |
| Supervisor         | 2026.07.5         |
| Operating System   | 18.2              |
| Frontend           | 20260729.6        |

---

## Opbouw

De installatie bestaat uit verschillende onderdelen die binnen Home Assistant met elkaar samenwerken.

De belangrijkste onderdelen zijn:

- **Home Assistant** – centrale besturing en gebruikersinterface
- **ICS-2000** – bediening van KaKu-apparaten
- **RFLink** – ontvangen van KaKu-signalen en terugkoppelen van de status
- **Template Lights** – combineren van bediening en status tot één centrale Home Assistant-entiteit

De technische configuratie van deze onderdelen wordt in afzonderlijke pagina's beschreven.

---

## Documentatie

De documentatie is per onderdeel en apparaat opgebouwd.

### Integraties

- [RFLink](rflink.md)
- [KaKu](kaku.md)

### Apparaten

- [Keukenhanglamp](lampen/keuken-hanglamp.md)

### Overige configuratie

- [Dashboard](dashboard.md)
- [Probleemoplossing](probleemoplossing.md)

---

## Centrale aanpak

Waar mogelijk wordt op het Home Assistant-dashboard één centrale entiteit gebruikt voor een apparaat.

De onderliggende technische entiteiten, zoals RFLink- en ICS-2000-entiteiten, worden daarbij op de achtergrond gebruikt.

Dit houdt het dashboard overzichtelijk en maakt het mogelijk om verschillende systemen achter één Home Assistant-entiteit te combineren.
