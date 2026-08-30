# Probleemoplossing

## Inleiding

Deze pagina bevat algemene informatie over het onderzoeken van problemen binnen de Home Assistant-installatie.

Voor apparaatspecifieke problemen wordt verwezen naar de documentatie van het betreffende apparaat.

---

## Home Assistant logs

Bij problemen wordt eerst gekeken naar:

**Instellingen → Systeem → Logboeken**

Hier kunnen foutmeldingen en waarschuwingen van Home Assistant worden bekeken.

---

## RFLink problemen

Bij problemen met KaKu-statussen kan tijdelijk debug logging voor RFLink worden ingeschakeld.

    logger:
      logs:
        rflink: debug
        homeassistant.components.rflink: debug

Daarmee kan worden gecontroleerd of het radiosignaal Home Assistant bereikt.

---

## Controle van entiteiten

Via:

**Ontwikkelaarstools → Statussen**

kan de actuele toestand van een entiteit worden bekeken.

Hierbij kunnen onder andere de volgende waarden worden gecontroleerd:

- `state`
- `brightness`
- `supported_color_modes`
- `friendly_name`

Dit is vooral nuttig bij Template Lights.

---

## Template Lights

Wanneer een Template Light niet correct werkt, moet worden gecontroleerd:

1. of de onderliggende status-entiteit correct verandert;
2. of de Template Light deze status overneemt;
3. of de gebruikte service daadwerkelijk werkt;
4. of de juiste ICS-2000-entiteit wordt aangestuurd.

Bij een probleem met de keukenhanglamp kan bijvoorbeeld worden gekeken naar:

    light.newkaku_005ee400_3

    light.hanglamp_keuken_ics2000

    light.hanglamp_keuken

---

## Herstart van Home Assistant

Bij een herstart kan de status van KaKu-apparaten tijdelijk onbekend of onjuist zijn.

Dit komt doordat KaKu geen actuele toestand terugstuurt naar Home Assistant.

Zodra opnieuw een KaKu-signaal wordt ontvangen door RFLink, kan de status weer worden bijgewerkt.

Dit gedrag is beschreven in de apparaatspecifieke documentatie.
