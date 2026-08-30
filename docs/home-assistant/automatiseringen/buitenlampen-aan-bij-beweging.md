# Buitenlamp schakelen o.b.v. bewegingsdetectie

## Doel

De buitenlampen bij de voordeur worden automatisch ingeschakeld wanneer er na zonsondergang beweging wordt gedetecteerd door de Reolink-deurbel.

De lampen worden vervolgens 30 seconden ingeschakeld en daarna automatisch weer uitgeschakeld.

Daarbij is een belangrijke voorwaarde ingesteld:

> Als de buitenlamp al handmatig was ingeschakeld, mag de automatisering deze niet na 30 seconden weer uitschakelen.

Op deze manier kan de automatische verlichting worden gebruikt zonder dat een handmatig ingeschakelde buitenlamp onverwacht wordt uitgezet.

## Gebruikte entiteiten

| Functie                          | Entiteit                                     |
| -------------------------------- | -------------------------------------------- |
| Bewegingsdetectie voordeur       | `binary_sensor.voordeur_beweging`            |
| Centrale schakelaar buitenlampen | `light.buitenlampen_voordeur_central_switch` |

De bewegingsdetectie is afkomstig van de Reolink-deurbel.

## Werking

De automatisering bestaat uit een trigger, twee voorwaarden en drie acties.

### 1. Trigger: bewegingsdetectie

De automatisering wordt getriggerd door:

```yaml
- trigger: state
  entity_id: binary_sensor.voordeur_beweging
  to: "on"
```

Dit betekent dat de automatisering wordt gestart wanneer de bewegingssensor naar de toestand `on` verandert.

Het gaat hierbij om een **statusovergang**:

```text
off → on
```

Wanneer de sensor al `on` is, wordt de automatisering niet opnieuw getriggerd zolang de sensor `on` blijft.

Een overgang van:

```text
on → off
```

is geen trigger voor deze automatisering.

De automatisering reageert dus op het moment waarop de bewegingssensor naar `on` gaat en niet op iedere afzonderlijke beweging zolang de sensor al `on` staat.

### 2. Voorwaarde: het is na zonsondergang

De eerste voorwaarde is:

```yaml
- condition: sun
  after: sunset
  enabled: true
```

De automatisering wordt alleen verder uitgevoerd wanneer de zon onder is.

Wanneer de bewegingsdetectie overdag plaatsvindt, wordt de automatisering wel getriggerd, maar wordt deze vervolgens door deze voorwaarde beëindigd.

Er worden dan geen acties uitgevoerd.

### 3. Voorwaarde: de lamp staat uit

De tweede voorwaarde is:

```yaml
- condition: state
  entity_id: light.buitenlampen_voordeur_central_switch
  state: "off"
```

Deze voorwaarde controleert de toestand van de centrale schakelaar op het moment dat de automatisering wordt uitgevoerd.

De automatisering gaat alleen verder wanneer de lamp op dat moment `off` is.

Dit voorkomt dat een lamp die al handmatig is ingeschakeld door deze automatisering na 30 seconden wordt uitgeschakeld.

#### Voorbeeld: lamp staat al aan

Stel:

1. De buitenlamp is handmatig ingeschakeld.
2. De lamp staat daardoor op `on`.
3. De Reolink-deurbel detecteert beweging.
4. De automatisering wordt getriggerd.
5. De zon is onder.
6. De tweede voorwaarde controleert de lamp.
7. De lamp staat `on`.
8. De voorwaarde is niet waar.
9. De automatisering wordt beëindigd.

De acties worden in dit geval **niet uitgevoerd**.

De automatisering geeft dus geen `light.turn_off`-opdracht en de handmatig ingeschakelde lamp blijft aan.

### 4. Lamp inschakelen

Wanneer beide voorwaarden waar zijn, wordt de lamp ingeschakeld:

```yaml
- action: light.turn_on
  target:
    entity_id: light.buitenlampen_voordeur_central_switch
```

De centrale schakelaar wordt hierbij gebruikt om de buitenlamp te bedienen.

### 5. Wachten gedurende 30 seconden

Daarna wordt de uitvoering 30 seconden gepauzeerd:

```yaml
- delay:
    seconds: 30
```

De actieve uitvoering van de automatisering wacht gedurende deze periode.

De delay is onderdeel van de actieve automatisering en is geen afzonderlijke timer die onafhankelijk van de automatisering blijft lopen.

### 6. Lamp uitschakelen

Na afloop van de 30 seconden wordt de lamp uitgeschakeld:

```yaml
- action: light.turn_off
  target:
    entity_id: light.buitenlampen_voordeur_central_switch
```

Belangrijk hierbij is dat er **voor deze actie geen nieuwe controle wordt uitgevoerd** of de lamp nog steeds door de automatisering was ingeschakeld.

Bijvoorbeeld:

1. De automatisering schakelt de lamp aan.
2. Na 10 seconden schakelt iemand de lamp handmatig uit.
3. Na 30 seconden bereikt de automatisering alsnog de `light.turn_off`-actie.

De lamp is dan al uit. De `light.turn_off`-actie heeft in dat geval geen zichtbaar extra effect.

Andersom:

1. De automatisering schakelt de lamp aan.
2. Na 10 seconden wordt de lamp handmatig opnieuw ingeschakeld.
3. Na 30 seconden voert de automatisering `light.turn_off` uit.

In dat geval kan de automatisering de lamp dus alsnog uitschakelen.

De bescherming tegen het uitschakelen van een handmatig ingeschakelde lamp geldt daarom specifiek voor de toestand **op het moment dat de automatisering wordt getriggerd**.

## `mode: restart`

De automatisering gebruikt:

```yaml
mode: restart
```

Dit betekent dat wanneer de automatisering opnieuw wordt getriggerd terwijl er al een uitvoering actief is, de huidige uitvoering wordt gestopt en een nieuwe uitvoering wordt gestart.

Bij deze automatisering is echter belangrijk hoe de trigger is gedefinieerd.

De trigger is:

```yaml
- trigger: state
  entity_id: binary_sensor.voordeur_beweging
  to: "on"
```

Een nieuwe uitvoering ontstaat alleen wanneer de bewegingssensor opnieuw de overgang maakt:

```text
off → on
```

### Voorbeeld

Wanneer de sensor langere tijd `on` blijft:

```text
20:00:00  off → on
20:00:00  automatisering start
20:00:00  lamp aan
20:00:00  delay van 30 seconden

20:00:10  sensor blijft on
20:00:20  sensor blijft on
20:00:30  delay afgelopen
20:00:30  lamp uit
```

De beweging die tussen 20:00:00 en 20:00:30 plaatsvindt, veroorzaakt geen nieuwe trigger zolang de sensor `on` blijft.

### Wanneer wordt `mode: restart` wel relevant?

Als de bewegingssensor tussendoor weer `off` wordt en daarna opnieuw `on`, ontstaat er een nieuwe trigger.

Bijvoorbeeld:

```text
20:00:00  off → on
20:00:00  automatisering start
20:00:00  lamp aan

20:00:10  on → off

20:00:15  off → on
20:00:15  nieuwe trigger
20:00:15  huidige uitvoering wordt gestopt
20:00:15  nieuwe uitvoering start
20:00:15  delay van 30 seconden begint opnieuw
```

In dit geval zorgt `mode: restart` ervoor dat de oorspronkelijke uitvoering wordt afgebroken en opnieuw wordt gestart.

## Belangrijke consequentie

De huidige automatisering betekent technisch gezien **niet**:

> "De lamp blijft aan totdat er 30 seconden geen beweging meer is."

De automatisering betekent:

> "Wanneer de bewegingssensor naar `on` gaat, de zon onder is en de lamp op dat moment uit staat, wordt de lamp aangezet. Na 30 seconden wordt de lamp door deze uitvoering weer uitgezet."

Dit onderscheid is belangrijk omdat de bewegingssensor gedurende een bepaalde periode `on` kan blijven.

Als het doel zou zijn om de lamp **30 seconden na de laatste bewegingsdetectie** uit te schakelen, dan zou de automatisering anders moeten worden opgebouwd.

## Volledige automatisering

```yaml
- id: buitenlamp_voordeur_persoon_detectie
  alias: Buitenlamp voordeur - persoon gedetecteerd
  description: Zet de buitenlamp na zonsondergang 30 seconden aan bij persoonsdetectie
  triggers:
    - trigger: state
      entity_id: binary_sensor.voordeur_beweging
      to: "on"

  conditions:
    - condition: sun
      after: sunset
      enabled: true

    - condition: state
      entity_id: light.buitenlampen_voordeur_central_switch
      state: "off"

  actions:
    - action: light.turn_on
      target:
        entity_id: light.buitenlampen_voordeur_central_switch

    - delay:
        seconds: 30

    - action: light.turn_off
      target:
        entity_id: light.buitenlampen_voordeur_central_switch

  mode: restart
```

## Samenvatting

De automatisering zorgt ervoor dat de buitenlamp bij de voordeur:

- alleen **na zonsondergang** automatisch wordt ingeschakeld;
- reageert op een overgang van `off` naar `on` van de Reolink-bewegingssensor;
- alleen wordt uitgevoerd wanneer de centrale schakelaar op dat moment `off` staat;
- de lamp 30 seconden inschakelt;
- daarna een `light.turn_off` uitvoert;
- een lamp die al aan stond bij het starten van de automatisering niet door deze automatisering uitschakelt;
- niet opnieuw wordt getriggerd zolang de bewegingssensor `on` blijft;
- bij een nieuwe `off → on`-overgang tijdens een actieve uitvoering door `mode: restart` opnieuw begint.

### Belangrijk

De huidige automatisering beschermt alleen tegen een lamp die **al aan stond op het moment waarop de automatisering werd getriggerd**.

Wanneer de lamp tijdens de 30 seconden op een andere manier wordt bediend, wordt daar vlak voor de `light.turn_off`-actie niet opnieuw op gecontroleerd.
