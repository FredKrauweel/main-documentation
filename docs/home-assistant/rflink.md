# RFLink

## Inleiding

RFLink wordt binnen deze Home Assistant-installatie gebruikt als ontvanger voor 433 MHz-signalen.

De belangrijkste toepassing is het ontvangen van signalen van KaKu-apparaten, zodat Home Assistant kan zien wanneer een apparaat via een fysieke afstandsbediening of wandschakelaar wordt bediend.

---

## Hardware

De RFLink Gateway bestaat uit:

- Arduino Mega 2560
- RFLink firmware V1.1 R51
- 433 MHz RF-ontvanger

De RFLink is via USB aangesloten op de Home Assistant-omgeving.

De seriële poort die door Home Assistant wordt gebruikt is:

    /dev/ttyUSB0

---

## Home Assistant-configuratie

RFLink is via YAML geconfigureerd.

    rflink:
      port: /dev/ttyUSB0
      wait_for_ack: false
      light:
        automatic_add: true
      sensor:
        automatic_add: true

Met `automatic_add` kunnen door RFLink herkende apparaten automatisch als entiteiten in Home Assistant worden toegevoegd.

---

## Gebruik binnen Home Assistant

RFLink wordt voornamelijk gebruikt voor:

- ontvangen van KaKu-signalen;
- herkennen van KaKu-apparaten;
- doorgeven van ON/OFF-status aan Home Assistant;
- doorgeven van brightness-informatie wanneer deze beschikbaar is.

RFLink wordt hierbij voornamelijk als **statusbron** gebruikt.

De daadwerkelijke bediening van bepaalde lampen loopt via de ICS-2000.

---

## Debug logging

Bij problemen met RFLink kan tijdelijk debug logging worden ingeschakeld.

    logger:
      logs:
        rflink: debug
        homeassistant.components.rflink: debug

Hiermee kan worden gecontroleerd of RFLink signalen ontvangt en hoe Home Assistant deze verwerkt.

Na het oplossen van een probleem kan de uitgebreide logging weer worden uitgeschakeld.

---

## Belangrijk

RFLink ontvangt de radiosignalen van KaKu, maar KaKu gebruikt eenrichtingscommunicatie.

Daarom kan Home Assistant alleen weten dat een apparaat is gewijzigd wanneer RFLink daadwerkelijk een radiosignaal ontvangt.

Dit heeft bijvoorbeeld gevolgen voor de status na een Home Assistant-herstart.
