# KaKu

## Inleiding

KaKu is het gebruikte 433 MHz-systeem voor verschillende lampen en schakelaars binnen de installatie.

De KaKu-apparaten kunnen onder andere worden bediend via:

- afstandsbedieningen;
- draadloze wandschakelaars;
- de ICS-2000;
- Home Assistant.

---

## KaKu en Home Assistant

De KaKu-apparaten worden binnen Home Assistant via verschillende routes gebruikt.

Voor de bediening wordt de ICS-2000 gebruikt.

Voor het ontvangen van signalen wordt RFLink gebruikt.

De basisopbouw is:

    KaKu bediening
          ↓
       RFLink
          ↓
    Home Assistant

en voor bediening vanuit Home Assistant:

    Home Assistant
          ↓
      ICS-2000
          ↓
         KaKu
          ↓
         lamp

---

## Eenrichtingscommunicatie

Een belangrijk kenmerk van KaKu is dat de communicatie in principe eenrichtingsverkeer is.

Een KaKu-apparaat meldt niet zelfstandig zijn actuele fysieke toestand terug aan Home Assistant.

Daarom kan bijvoorbeeld de ICS-2000-entiteit een andere status hebben dan de werkelijke toestand van de lamp wanneer deze met een andere KaKu-zender is bediend.

RFLink wordt gebruikt om dit gedeeltelijk op te lossen door de KaKu-signalen te ontvangen.

---

## Centrale entiteiten

Wanneer een KaKu-lamp zowel via de ICS-2000 als via een fysieke KaKu-bediening wordt gebruikt, wordt bij voorkeur een centrale Template Light gebruikt.

Deze centrale entiteit combineert:

- status vanuit RFLink;
- bediening via de ICS-2000;
- brightness waar beschikbaar.

Hierdoor kan op het dashboard één centrale entiteit worden gebruikt.

Een voorbeeld hiervan is de keukenhanglamp.

Zie:

[Keukenhanglamp](lampen/keuken-hanglamp.md)
