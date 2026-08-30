# Home Assistant – KaKu keukenhanglamp met RFLink en ICS-2000

## 1. Doel

Doel is om de KaKu-keukenhanglamp vanuit Home Assistant via één centrale schakelaar te kunnen bedienen, terwijl de actuele status ook wordt bijgewerkt wanneer de lamp buiten Home Assistant wordt bediend.

De lamp kan op verschillende manieren worden bediend:

- KaKu-afstandsbediening
- KaKu-wandschakelaar
- ICS-2000-app
- Home Assistant

Omdat KaKu eenrichtingscommunicatie gebruikt, is voor het ontvangen van de status een RFLink-ontvanger nodig.

De uiteindelijke oplossing gebruikt daarom:

- **RFLink** voor het ontvangen van KaKu-signalen en het bepalen van de status.
- **ICS-2000** voor het daadwerkelijk aansturen van de lamp vanuit Home Assistant.
- **Een centrale Template Light** als enige lamp die op het Home Assistant-dashboard wordt gebruikt.

---

## 2. Home Assistant-versie

De configuratie is gemaakt met:

    Installatiemethode: Home Assistant OS
    Core:               2026.8.1
    Supervisor:         2026.07.5
    Operating System:   18.2
    Frontend:           20260729.6

---

## 3. Hardware

### RFLink

Gebruikte hardware:

- Arduino Mega 2560
- RFLink firmware V1.1 R51
- 433 MHz RF-ontvanger

RFLink is aangesloten op Home Assistant via:

    /dev/ttyUSB0

De RFLink ontvangt de KaKu/NewKaku-signalen van de afstandsbediening en wandschakelaar.

### ICS-2000

De ICS-2000 wordt gebruikt om de lamp vanuit Home Assistant aan te sturen.

De Home Assistant-entiteit van de ICS-2000 voor deze lamp is:

    light.hanglamp_keuken_ics2000

---

## 4. RFLink-integratie configureren

De RFLink-integratie is via YAML geconfigureerd.

    rflink:
      port: /dev/ttyUSB0
      wait_for_ack: false
      light:
        automatic_add: true
      sensor:
        automatic_add: true

Hierbij wordt `/dev/ttyUSB0` gebruikt als seriële verbinding met de RFLink Arduino.

Met `automatic_add: true` kunnen door RFLink herkende KaKu-apparaten automatisch als Home Assistant-entiteiten worden aangemaakt.

---

## 5. RFLink debug logging

Tijdens het instellen en testen is debug logging ingeschakeld:

    logger:
      logs:
        rflink: debug
        homeassistant.components.rflink: debug

Hiermee kan worden gecontroleerd of RFLink daadwerkelijk radiosignalen ontvangt.

Bijvoorbeeld:

    20;01;NewKaku;ID=005ee400;SWITCH=3;CMD=ON;

of:

    20;02;NewKaku;ID=005ee400;SWITCH=3;CMD=OFF;

Home Assistant decodeert deze berichten vervolgens naar een RFLink-entiteit.

---

## 6. Juiste RFLink-entiteit bepalen

Voor de keukenhanglamp werd uiteindelijk de volgende RFLink-entiteit gebruikt:

    light.newkaku_005ee400_3

Deze entiteit verandert wanneer de lamp via de KaKu-afstandsbediening of KaKu-wandschakelaar wordt bediend.

Bij inschakelen:

    KaKu ON
        ↓
    RFLink
        ↓
    light.newkaku_005ee400_3 = on

Bij uitschakelen:

    KaKu OFF
        ↓
    RFLink
        ↓
    light.newkaku_005ee400_3 = off

Deze RFLink-entiteit wordt daarom gebruikt als statusbron.

---

## 7. ICS-2000-entiteit bepalen

De ICS-2000-entiteit voor de keukenhanglamp is:

    light.hanglamp_keuken_ics2000

Deze entiteit wordt gebruikt voor de daadwerkelijke bediening van de lamp.

De ICS-2000-entiteit ondersteunt:

- aan
- uit
- dimmen

Dimmen vanuit Home Assistant via deze entiteit werkt.

Bijvoorbeeld:

    action: light.turn_on
    target:
      entity_id: light.hanglamp_keuken_ics2000
    data:
      brightness_pct: 55

De lamp wordt hiermee daadwerkelijk naar de gewenste helderheid gedimd.

---

## 8. Waarom de ICS-2000-entiteit niet als statusbron wordt gebruikt

Tijdens het testen bleek dat de ICS-2000-entiteit niet automatisch wordt bijgewerkt wanneer de lamp met een andere KaKu-zender wordt bediend.

Bijvoorbeeld:

    KaKu-afstandsbediening → lamp UIT

Resultaat:

    light.newkaku_005ee400_3      = off
    light.hanglamp_keuken_ics2000 = on

Andersom:

    KaKu-afstandsbediening → lamp AAN

Resultaat:

    light.newkaku_005ee400_3      = on
    light.hanglamp_keuken_ics2000 = on

De ICS-2000-entiteit is daarom niet geschikt als betrouwbare bron voor de fysieke lampstatus.

---

## 9. Centrale Template Light

Om bediening en status te combineren is een centrale Template Light gemaakt.

De zichtbare naam is:

    Keuken hanglamp - central switch

De unieke ID is:

    hanglamp_keuken_centraal

De Home Assistant-entiteit is:

    light.hanglamp_keuken

De centrale schakelaar wordt gebruikt op het Home Assistant-dashboard.

---

## 10. Naam, unique_id en alias

Bij de centrale Template Light zijn drie begrippen belangrijk.

### Name

De naam van de Template Light:

    name: "Keuken hanglamp - central switch"

Dit is de zichtbare naam van de entiteit.

### Unique ID

De unieke ID:

    unique_id: hanglamp_keuken_centraal

Hiermee kan Home Assistant de Template Light uniek identificeren.

### Alias

Bij automatiseringen en scripts kan een alias worden gebruikt om de actie herkenbaar te maken.

Bijvoorbeeld:

    alias: Keuken hanglamp centraal

Een alias is iets anders dan de `name` en `unique_id` van de Template Light.

---

## 11. Eerste versie van de centrale Template Light

De basisversie van de centrale Template Light was:

    template:
      - light:
          - name: "Keuken hanglamp - central switch"
            unique_id: hanglamp_keuken_centraal

            state: >
              {{ is_state('light.newkaku_005ee400_3', 'on') }}

            turn_on:
              - action: light.turn_on
                target:
                  entity_id: light.hanglamp_keuken_ics2000

            turn_off:
              - action: homeassistant.turn_off
                target:
                  entity_id: light.hanglamp_keuken_ics2000

Hiermee ontstaat een centrale lamp waarbij:

- de status afkomstig is van RFLink;
- inschakelen via de ICS-2000 gebeurt;
- uitschakelen via de ICS-2000 gebeurt.

---

## 12. Waarom `homeassistant.turn_off` is gebruikt

Voor het uitschakelen bleek:

    action: light.turn_off

in deze situatie niet te werken.

Daarom wordt:

    action: homeassistant.turn_off

gebruikt.

De werkende configuratie is:

    turn_off:
      - action: homeassistant.turn_off
        target:
          entity_id: light.hanglamp_keuken_ics2000

Deze configuratie is getest en werkt.

---

## 13. Centrale Template Light dimbaar maken

De eerste versie van de centrale switch was alleen aan/uit.

De status liet zien:

    supported_color_modes: onoff
    color_mode: onoff
    supported_features: 0

Daardoor was op het dashboard geen brightness-regelaar beschikbaar.

De centrale Template Light is uitgebreid met een `level` en `set_level`.

De brightness wordt hierbij uit de RFLink-entiteit gehaald.

De uiteindelijke configuratie is:

    template:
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

---

## 14. Werking van de centrale Template Light

De centrale switch heeft een duidelijke scheiding tussen status en bediening.

### Status

De status wordt bepaald door RFLink:

    light.newkaku_005ee400_3
                ↓
           state template
                ↓
        centrale switch

### Brightness

De brightness wordt eveneens uit RFLink gehaald:

    light.newkaku_005ee400_3
                ↓
              level
                ↓
        centrale switch

### Aanzetten

De centrale switch stuurt de ICS-2000 aan:

    centrale switch
           ↓
    light.hanglamp_keuken_ics2000
           ↓
        ICS-2000
           ↓
          lamp

### Uitzetten

Ook uitschakelen gaat via de ICS-2000:

    centrale switch
           ↓
    homeassistant.turn_off
           ↓
    light.hanglamp_keuken_ics2000
           ↓
          lamp

### Dimmen

De brightness van de centrale switch wordt doorgestuurd naar de ICS-2000:

    centrale switch
           ↓
        set_level
           ↓
    light.hanglamp_keuken_ics2000
           ↓
        ICS-2000
           ↓
          lamp

---

## 15. Dimmen vanuit Home Assistant

Dimmen via de centrale switch werkt.

Bijvoorbeeld:

    action: light.turn_on
    target:
      entity_id: light.hanglamp_keuken
    data:
      brightness_pct: 55

De centrale Template Light vertaalt dit naar een `brightness`-waarde voor de ICS-2000-entiteit.

De lamp wordt daadwerkelijk gedimd.

Tijdens het testen is vastgesteld dat zowel:

    light.hanglamp_keuken

als:

    light.hanglamp_keuken_ics2000

de nieuwe brightness weergeven wanneer de lamp vanuit de centrale switch wordt gedimd.

---

## 16. Externe aan/uit-bediening

Wanneer de lamp met een KaKu-afstandsbediening of wandschakelaar wordt bediend, ontvangt RFLink het signaal.

Bij inschakelen:

    KaKu ON
      ↓
    RFLink
      ↓
    light.newkaku_005ee400_3 = on
      ↓
    centrale switch = on

Bij uitschakelen:

    KaKu OFF
      ↓
    RFLink
      ↓
    light.newkaku_005ee400_3 = off
      ↓
    centrale switch = off

Dit werkt betrouwbaar voor aan/uit.

---

## 17. ICS-2000-status bij externe bediening

De ICS-2000-entiteit verandert hierbij niet noodzakelijk mee.

Bijvoorbeeld:

    KaKu OFF

kan resulteren in:

    RFLink-entiteit       = off
    centrale switch       = off
    ICS-2000-entiteit     = on

Dit is geen probleem voor de centrale switch, omdat de centrale switch zijn status uit RFLink haalt.

---

## 18. Externe brightness

Bij dimmen via de KaKu/ICS-2000-app kan RFLink de brightness van:

    light.newkaku_005ee400_3

bijwerken.

De centrale switch gebruikt deze waarde als `level`.

Dit werkt echter niet altijd volledig consistent.

Soms wordt de brightness correct bijgewerkt en soms niet.

De oorzaak ligt waarschijnlijk bij de manier waarop de KaKu/RFLink-combinatie de dim-informatie terugmeldt.

Aan/uit-status is betrouwbaarder dan de absolute dimstand.

---

## 19. Belangrijk onderscheid

De uiteindelijke oplossing gebruikt bewust twee verschillende bronnen:

| Functie           | Bron     |
| ----------------- | -------- |
| Aan/uit-status    | RFLink   |
| Brightness-status | RFLink   |
| Aanzetten         | ICS-2000 |
| Uitzetten         | ICS-2000 |
| Dimmen            | ICS-2000 |

Dit is noodzakelijk omdat de ICS-2000 wel de lamp kan bedienen, maar niet betrouwbaar de toestand terugmeldt wanneer de lamp via een andere KaKu-zender wordt bediend.

---

## 20. Testresultaten

De volgende testen zijn uitgevoerd.

### Aanzetten via centrale switch

    Centrale switch → ON

Resultaat:

    Lamp = ON

Status wordt correct weergegeven.

### Uitzetten via centrale switch

    Centrale switch → OFF

Resultaat:

    Lamp = OFF

### Dimmen via centrale switch

    Centrale switch → brightness wijzigen

Resultaat:

    Lamp = gedimd
    ICS-2000 brightness verandert
    Centrale switch brightness verandert

### Aanzetten via KaKu

    KaKu → ON

Resultaat:

    RFLink = ON
    Centrale switch = ON

### Uitzetten via KaKu

    KaKu → OFF

Resultaat:

    RFLink = OFF
    Centrale switch = OFF

De ICS-2000-entiteit blijft hierbij soms op de oude toestand staan.

### Dimmen via KaKu/ICS-2000-app

Dit werkt fysiek.

De RFLink-entiteit kan daarbij de brightness veranderen.

De centrale switch neemt die brightness soms correct over, maar dit is niet in alle situaties betrouwbaar.

---

## 21. Probleem na Home Assistant-herstart

Na een Home Assistant-herstart zijn de RFLink-statussen niet automatisch bekend.

Dit komt doordat KaKu een eenrichtingsprotocol gebruikt.

Na een restart kan Home Assistant bijvoorbeeld niet weten of de lamp fysiek aan of uit staat totdat RFLink opnieuw een signaal ontvangt.

De centrale switch is afhankelijk van:

    light.newkaku_005ee400_3

en heeft daardoor hetzelfde probleem.

---

## 22. Mogelijke oplossing voor status na restart

Een mogelijke vervolgstap is een Helper te gebruiken als persistent geheugen.

Bijvoorbeeld:

    input_boolean.keuken_hanglamp_laatste_status

De centrale switch kan dan de laatst bekende toestand opslaan.

Conceptueel:

    centrale switch
           ↓
    laatste bekende status
           ↓
       input_boolean
           ↓
    blijft bewaard na restart

Na een restart kan de laatst bekende toestand opnieuw worden gebruikt.

Dit is echter niet hetzelfde als de actuele fysieke toestand.

Wanneer Home Assistant uit staat en de lamp ondertussen met een KaKu-afstandsbediening wordt bediend, kan Home Assistant dit niet weten totdat er opnieuw een RFLink-signaal wordt ontvangen.

Deze uitbreiding is daarom een mogelijke volgende stap en maakt geen onderdeel uit van de huidige werkende configuratie.

---

## 23. Definitieve architectuur

De uiteindelijke werking van één lamp is:

                         +-------------------+
                         | KaKu afstandsbed. |
                         +---------+---------+
                                   |
                                   | 433 MHz
                                   v
                         +-------------------+
                         |      RFLink       |
                         |   Arduino Mega    |
                         +---------+---------+
                                   |
                                   v
                    +---------------------------+
                    | light.newkaku_005ee400_3  |
                    |                           |
                    | Status + brightness       |
                    +------------+--------------+
                                 |
                                 v
                    +---------------------------+
                    | light.hanglamp_keuken     |
                    |                           |
                    | Keuken hanglamp -        |
                    | central switch            |
                    +------------+--------------+
                                 |
                                 | bediening
                                 v
                    +---------------------------+
                    | light.hanglamp_keuken_    |
                    | ics2000                   |
                    +------------+--------------+
                                 |
                                 v
                    +---------------------------+
                    |         ICS-2000          |
                    +------------+--------------+
                                 |
                                 v
                    +---------------------------+
                    |      Keuken hanglamp      |
                    +---------------------------+

---

## 24. Samenvatting

De belangrijkste ontwerpkeuze is het scheiden van **status** en **bediening**.

    STATUS
    RFLink → KaKu → Home Assistant

    BEDIENING
    Home Assistant → ICS-2000 → KaKu → lamp

De centrale Template Light combineert beide.

    Keuken hanglamp - central switch
    |
    ├── state
    |   └── light.newkaku_005ee400_3
    |
    ├── level
    |   └── light.newkaku_005ee400_3
    |
    ├── turn_on
    |   └── light.hanglamp_keuken_ics2000
    |
    ├── turn_off
    |   └── light.hanglamp_keuken_ics2000
    |
    └── set_level
        └── light.hanglamp_keuken_ics2000

Hiermee is één lamp volledig bruikbaar vanuit het Home Assistant-dashboard, terwijl externe KaKu-bediening voor aan/uit ook in Home Assistant wordt teruggekoppeld.

---

## 25. Huidige status

| Functie                                       | Resultaat                 |
| --------------------------------------------- | ------------------------- |
| Aanzetten via centrale switch                 | ✅                        |
| Uitzetten via centrale switch                 | ✅                        |
| Dimmen via centrale switch                    | ✅                        |
| Brightness centrale switch bij eigen dimactie | ✅                        |
| KaKu ON detecteren                            | ✅                        |
| KaKu OFF detecteren                           | ✅                        |
| Centrale switch volgt externe ON/OFF          | ✅                        |
| Externe dimactie detecteren                   | ⚠️ Niet altijd consistent |
| ICS-2000 als betrouwbare statusbron           | ❌                        |
| Status behouden na HA-restart                 | ⚠️ Nog niet opgelost      |

---

## 26. Conclusie

Voor KaKu-apparaten die vanuit Home Assistant én via externe KaKu-zenders moeten kunnen worden bediend, is de combinatie van **RFLink + ICS-2000 + Template Light** een bruikbare oplossing.

De Template Light fungeert hierbij als centrale interface voor het dashboard:

    RFLink
      → status

    ICS-2000
      → bediening

    Template Light
      → centrale interface

De belangrijkste beperking blijft dat KaKu eenrichtingscommunicatie gebruikt. Daardoor kan Home Assistant na een restart of bij bepaalde dimacties niet altijd de werkelijke fysieke toestand van de lamp kennen.
