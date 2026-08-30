# KaKu/RFLink status bijhouden in Home Assistant

## 1. Naamgeving van de entiteiten

Voor KaKu-apparaten hanteren we de volgende naamgevingsconventie:

| Type     | Naam                                        | Functie                                                          |
| -------- | ------------------------------------------- | ---------------------------------------------------------------- |
| Template | `Hanglamp (keuken) - central switch`        | Centrale bediening en status                                     |
| ICS-2000 | `Hanglamp (keuken) - ics2000`               | Daadwerkelijke bediening via de ICS-2000                         |
| RFLink   | `Hanglamp (keuken) - RFLink`                | Centrale RFLink-entiteit                                         |
| RFLink   | `Hanglamp (keuken) wandschakelaar - RFLink` | RFLink-signaal van de wandschakelaar                             |
| RFLink   | `Hanglamp (keuken) ab 1 knop x - RFLink`    | RFLink-signaal van een specifieke knop van een afstandsbediening |

De exacte naam wordt aangepast aan de ruimte en functie.

Het `entity_id` van een RFLink-entiteit laten we intact. Alleen de weergegeven naam wordt aangepast.

Bijvoorbeeld:

    light.newkaku_00d16b96_a

Dit technische `entity_id` blijft ongewijzigd.

## 2. RFLink: ontvangen signalen

Een fysieke wandschakelaar, afstandsbediening of een andere KaKu-zender veroorzaakt een RF-signaal.

RFLink ontvangt dit signaal en vertaalt het naar een RFLink-event.

Bijvoorbeeld:

    newkaku_00d16b96_a

Dit bestaat uit:

- protocol: `NewKaku`
- ID: `00d16b96`
- kanaal/schakelaar: `a`

Een AAN- en UIT-signaal van dezelfde knop zijn geen twee verschillende entiteiten. Het zijn verschillende commando's (`on` en `off`) van dezelfde RFLink-entiteit.

Bijvoorbeeld:

    light.newkaku_00d16b96_a

Deze entiteit kan zowel een `on` als een `off` event ontvangen.

## 3. Meerdere RFLink-entiteiten koppelen met een alias

Wanneer meerdere RFLink-zenders hetzelfde fysieke apparaat bedienen, kunnen deze RFLink-ID's via een alias aan één hoofd-RFLink-entiteit worden gekoppeld.

De RFLink-configuratie staat in:

    /config/rflink.yaml

In `configuration.yaml` wordt dit bestand opgenomen met:

    rflink: !include rflink.yaml

De inhoud van `rflink.yaml` is bijvoorbeeld:

    port: /dev/ttyUSB0
    wait_for_ack: false

    light:
      automatic_add: true

      devices:
        newkaku_005ee400_3:
          name: "Keuken hanglamp - RFLink"
          aliases:
            - newkaku_01651d56_b

        newkaku_00d16b96_a:
          name: "Buitenlampen (voordeur) - RFLink"
          aliases:
            - newkaku_0133136c_1

    sensor:
      automatic_add: true

In dit voorbeeld is `newkaku_005ee400_3` de hoofd-RFLink-entiteit.

Deze krijgt de naam:

    Keuken hanglamp - RFLink

De RFLink-ID `newkaku_01651d56_b` wordt via `aliases` aan dezelfde hoofdentiteit gekoppeld.

Hierdoor kunnen meerdere fysieke KaKu-bedieningen aan één RFLink-apparaat worden gekoppeld.

De RFLink-ID's die als alias zijn gekoppeld, worden niet meer als afzonderlijke zelfstandige entiteit gebruikt.

> **Let op:** noteer altijd welke RFLink-ID's bij een apparaat horen voordat aliases worden gewijzigd of verwijderd.

## 4. Centrale bediening

De daadwerkelijke bediening van de lamp loopt via de ICS-2000-entiteit.

De centrale Template Light vormt een laag bovenop deze ICS-2000-entiteit.

De structuur is:

    RFLink
       │
       │ ontvangen KaKu-signalen
       ▼
    RFLink-entiteit
       │
       │ status
       ▼
    Central switch
       │
       │ bediening
       ▼
    ICS-2000-entiteit
       │
       ▼
    KaKu-lamp

De RFLink-entiteit wordt gebruikt als bron voor de status.

De ICS-2000-entiteit wordt gebruikt voor de daadwerkelijke bediening van de lamp.

## 5. Template Light

De centrale Template Light krijgt een naam volgens:

    Hanglamp (keuken) - central switch

In de template wordt bepaald:

1. welke RFLink-entiteit als statusbron wordt gebruikt;
2. welke ICS-2000-entiteit daadwerkelijk wordt bediend.

De Template-configuratie staat in:

    /config/templates.yaml

In `configuration.yaml` wordt dit bestand opgenomen met:

    template: !include templates.yaml

Een voorbeeld van de Template Light:

    - light:
        - name: "Keuken hanglamp - central switch"
          unique_id: hanglamp_keuken_centraal

          state: >
            {{ is_state('light.newkaku_005ee400_3', 'on') }}

          level: >
            {{ state_attr('light.newkaku_005ee400_3', 'brightness') | int(0) }}

          turn_on:
            - action: light.turn_on
              target:
                entity_id: light.hanglamp_keuken_ics2000

          turn_off:
            - action: homeassistant.turn_off
              target:
                entity_id: light.hanglamp_keuken_ics2000

          set_level:
            - action: light.turn_on
              target:
                entity_id: light.hanglamp_keuken_ics2000
              data:
                brightness: "{{ brightness }}"

Hierbij is `light.newkaku_005ee400_3` de RFLink-entiteit die als statusbron wordt gebruikt.

`light.hanglamp_keuken_ics2000` is de ICS-2000-entiteit die de lamp daadwerkelijk aanstuurt.

### Belangrijk onderscheid

De Template Light is niet zelf de fysieke bediening van de lamp.

De Template Light is de centrale Home Assistant-laag.

De ICS-2000-entiteit zorgt voor de daadwerkelijke bediening.

RFLink zorgt voor het ontvangen van signalen van bijvoorbeeld:

- een wandschakelaar;
- een afstandsbediening;
- andere KaKu-zenders.

## 6. Status bewaren bij een herstart

KaKu gebruikt eenrichtingscommunicatie.

Home Assistant kan daardoor na een herstart niet altijd opnieuw aan de fysieke lamp vragen wat de actuele toestand is.

Daarom bewaren we de laatst bekende status in een `input_boolean`.

Voor iedere lamp kan hiervoor een helper worden aangemaakt.

Bijvoorbeeld:

    Keuken hanglamp - laatste status

De helper is in feite een boolean:

    ON  = lamp was laatst bekend als aan
    OFF = lamp was laatst bekend als uit

Een `input_boolean` bewaart zijn toestand over een normale Home Assistant-herstart.

## 7. De status-helper bijwerken

Met een automation wordt de helper bijgewerkt zodra de centrale schakelaar van toestand verandert.

De automation staat in:

    /config/automations.yaml

Voorbeeld:

    - id: '1786561459476'
      alias: Helper status hanglamp keuken bijwerken
      description: ''
      triggers:
        - trigger: state
          entity_id: light.hanglamp_keuken

      actions:
        - choose:
            - conditions:
                - condition: state
                  entity_id: light.hanglamp_keuken
                  state: 'on'
              sequence:
                - action: input_boolean.turn_on
                  target:
                    entity_id: input_boolean.keuken_hanglamp_laatste_status

          default:
            - action: input_boolean.turn_off
              target:
                entity_id: input_boolean.keuken_hanglamp_laatste_status

Hiermee wordt de helper iedere keer bijgewerkt wanneer de centrale schakelaar verandert.

## 8. Wat gebeurt er bij een herstart?

Bij een herstart blijft de waarde van:

    input_boolean.keuken_hanglamp_laatste_status

bewaard.

Deze waarde kan vervolgens bij het opstarten worden gebruikt om de centrale status opnieuw te initialiseren.

**Belangrijk:** alleen het bewaren van de helper is nog niet hetzelfde als het daadwerkelijk herstellen van de centrale Template Light. Daarvoor is een aparte opstartactie of automation nodig.

De statusketen is:

    RFLink ontvangt KaKu-signaal
                │
                ▼
          RFLink-entiteit
                │
                ▼
          Central switch
                │
                ▼
           Input boolean
                │
                ▼
        Laatste bekende status

De bedieningsketen is:

    Central switch
          │
          ▼
    ICS-2000-entiteit
          │
          ▼
       KaKu-lamp

## 9. Samenvatting

De verschillende onderdelen hebben ieder een eigen taak:

| Onderdeel             | Functie                                                           |
| --------------------- | ----------------------------------------------------------------- |
| **RFLink**            | Ontvangt de signalen van KaKu-zenders                             |
| **RFLink-alias**      | Koppelt meerdere RFLink-ID's aan één RFLink-device                |
| **RFLink-entiteit**   | Vertegenwoordigt het ontvangen RFLink-signaal                     |
| **ICS-2000-entiteit** | Stuurt de fysieke KaKu-lamp aan via de ICS-2000                   |
| **Template Light**    | Vormt de centrale bediening en statuslaag in Home Assistant       |
| **Input Boolean**     | Bewaart de laatst bekende status over een Home Assistant-herstart |
| **Automation**        | Houdt de status-helper gelijk aan de centrale schakelaar          |

De gewenste architectuur is daarmee:

    ┌──────────────────────┐
    │  Wandschakelaar      │
    └──────────┬───────────┘
               │ RF
               ▼
    ┌──────────────────────┐
    │       RFLink         │
    └──────────┬───────────┘
               │
               ▼
    ┌──────────────────────┐
    │   RFLink-entiteit    │
    └──────────┬───────────┘
               │
               ▼
    ┌──────────────────────┐
    │    Central switch    │
    │    Template Light    │
    └──────────┬───────────┘
               │
               │ bediening
               ▼
    ┌──────────────────────┐
    │      ICS-2000        │
    └──────────┬───────────┘
               │
               ▼
         ┌───────────┐
         │ KaKu-lamp │
         └───────────┘

De `input_boolean` voor de laatst bekende status staat naast deze keten en wordt door een automation bijgewerkt zodra de centrale schakelaar verandert.
