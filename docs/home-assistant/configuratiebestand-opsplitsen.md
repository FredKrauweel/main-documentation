# 1. Configuratiebestanden opsplitsen

## 2. Structuur

Om `configuration.yaml` overzichtelijk te houden, worden verschillende onderdelen van de configuratie in aparte YAML-bestanden geplaatst.

Alle bestanden staan rechtstreeks in `/config/`.

De structuur is:

    /config/
    ├── configuration.yaml
    ├── rflink.yaml
    ├── templates.yaml
    ├── automations.yaml
    ├── scripts.yaml
    ├── scenes.yaml
    ├── secrets.yaml
    └── themes/

Er wordt hierbij geen gebruik gemaakt van extra submappen of `packages` voor deze configuratie.

### `configuration.yaml`

De hoofdconfiguratie bevat de algemene instellingen en verwijzingen naar de afzonderlijke configuratiebestanden.

De huidige structuur is:

    # Loads default set of integrations. Do not remove.
    default_config:

    # Load frontend themes from the themes folder
    frontend:
      themes: !include_dir_merge_named themes

    automation: !include automations.yaml
    script: !include scripts.yaml
    scene: !include scenes.yaml

    light:
      - platform: ics2000
        mac: "00:12:a3:01:53:33"
        email: !secret ics2000_email
        password: !secret ics2000_password

    template: !include templates.yaml

    rflink: !include rflink.yaml

    logger:
      logs:
        rflink: debug
        homeassistant.components.rflink: debug

Hierdoor blijft `configuration.yaml` overzichtelijk.

## 3. Welke configuratie staat waar?

| Bestand              | Inhoud                                                                  |
| -------------------- | ----------------------------------------------------------------------- |
| `configuration.yaml` | Algemene configuratie en verwijzingen naar andere configuratiebestanden |
| `rflink.yaml`        | RFLink-configuratie en RFLink-aliases                                   |
| `templates.yaml`     | Template Lights en Template Covers                                      |
| `automations.yaml`   | Automatiseringen                                                        |
| `scripts.yaml`       | Scripts                                                                 |
| `scenes.yaml`        | Scenes                                                                  |
| `secrets.yaml`       | Wachtwoorden en andere geheime gegevens                                 |
| `themes/`            | Home Assistant-thema's                                                  |

De ICS-2000-configuratie blijft voorlopig in `configuration.yaml`, omdat dit de configuratie van de ICS-2000 `light`-integratie is.
