# Netwerkoptimalisatie: TP-Link Omada & Google Audio Speakers

Dit document beschrijft de herinrichting van het TP-Link Omada netwerk om het willekeurig wegvallen van de Google Audio speakers (stereo-paren) en de Google Nest Hub in Google Home en Home Assistant permanent op te lossen.

## Netwerkarchitectuur

Het netwerk bestaat uit drie TP-Link access points (AP's) achter een Odido Zyxel-modem (waarvan de ingebouwde wifi is uitgeschakeld):

1. **EAP225 V5** op 192.168.1.30 (Beheerd via centrale controller)
2. **EAP225 V2** op 192.168.1.31(Standalone beheer, wegens verouderde hardware)
3. **EAP245 V3** op 192.168.1.32 (Beheerd via centrale controller)

---

## 1. Centrale Omada Controller (Synology NAS)

Om de twee nieuwere access points centraal te beheren en mDNS-verkeer correct te routeren, draait de Omada SDN Controller in een Docker-container op de Synology NAS (`192.168.1.250:8043`).

### Docker Compose Configuratie

De container is ingericht via **Container Manager** onder `docker/omada/` met de submappen `data`, `logs` en `work`.

```yaml
version: "3.1"

services:
  omada-controller:
    image: mbentley/omada-controller:latest
    container_name: omada-controller
    restart: unless-stopped
    network_mode: host
    environment:
      - PUID=1026
      - PGID=100
      - TZ=Europe/Amsterdam
    volumes:
      - /volume1/docker/omada/data:/opt/tplink/teams/omada-controller/data
      - /volume1/docker/omada/logs:/opt/tplink/teams/omada-controller/logs
      - /volume1/docker/omada/work:/opt/tplink/teams/omada-controller/work
```

- **Bereikbaarheid:** De webinterface is na het opstarten (duurt 2-5 minuten) bereikbaar via `https://192.168.1.250:8043`.

---

## 2. Toegang & Koppeling Access Points (Adoption)

De twee nieuwere access points zijn gekoppeld (_Adopted_) aan de controller.

- **Centraal Wachtwoord:** Zodra een AP is gekoppeld, overschrijft de controller de lokale inloggegevens. Het gezamenlijke SSH-/beheerwachtwoord van deze AP's is terug te vinden via:  
  `Settings` > `Site` > `Device Account`.
- **Hardnekkige AP Reset:** Mocht een AP niet willen koppelen met de standaardgegevens (`admin`/`admin`), dwing dan een reset af:
  1. AP los halen
  2. Reset-knop indrukken en ingedrukt houden met een paperclip oid.
  3. Stroomkabel aansluiten met ingedrukte knop en **15-20 seconden** vasthouden.

---

## 3. Wifi- & Multicast-optimalisatie (De Google Fix)

Google Cast-apparaten gebruiken multicast (mDNS) om status en groepen door te geven. Omada-netwerken filteren dit standaard. De volgende instellingen lossen dit op:

### In de Omada Controller (Voor EAP225 V5 & EAP245 V3)

Bij de eerste adoptie wist de controller de bestaande configuratie van de AP's. De drie vertrouwde netwerken moeten eenmalig opnieuw worden aangemaakt via `Settings` > `Wireless Networks` > **`+ Create New Wireless Network`**:

1. **Het 2.4 GHz Hoofdnetwerk:**
   - _Network Name (SSID):_ Vul exact de 2.4 GHz naam (apfk-2.4ghz) in.
   - _Band:_ Vink alleen **2.4 GHz** aan (vink 5 GHz uit).
   - _Security:_ **WPA-Personal** (WPA2-PSK) met het vertrouwde wachtwoord.
   - _Multicast Fix:_ Open onderaan `Advanced Settings` > open `Beheer van multicast/broadcast` > vink **Multicast-naar-unicastconversie (IPv4 & IPv6) UIT**.
2. **Het 5 GHz Hoofdnetwerk:**
   - _Network Name (SSID):_ Vul exact de 5 GHz naam (apfk-5ghz) in.
   - _Band:_ Vink alleen **5 GHz** aan (vink 2.4 GHz uit).
   - _Security:_ **WPA-Personal** met het vertrouwde wachtwoord.
   - _Multicast Fix:_ Open onderaan `Advanced Settings` > `Beheer van multicast/broadcast` > vink **Multicast-naar-unicastconversie (IPv4 & IPv6) UIT**.
3. **Gastennetwerk (lidani-gasten):**
   - _Network Name (SSID):_ `lidani-gasten`
   - _Security:_ **WPA-Personal** met het gastenwachtwoord.
   - _Isolatie:_ Vink het vakje **Gastnetwerk (Guest Network)** aan. Dit zorgt ervoor dat gasten wel internet hebben, maar volledig worden afgeschermd van de Google-hardware, NAS en Home Assistant.

#### Aanvullende Controller Services:

- **mDNS Service:** Ga naar `Settings` > `Services` > `mDNS`. Klik op `+ Nieuwe regel maken`. Zet het type op **EAP**. Klik op `+ Add Service` en voeg handmatig twee services toe:
  - Naam: `GoogleCast` -> Service-ID: `_googlecast._tcp.local`
  - Naam: `HomeAssistant` -> Service-ID: `_home-assistant._tcp.local`  
    Vink alle gewenste services aan (inclusief AirPlay/Printers indien gewenst) en klik op **Toepassen**.
- **IGMP Snooping:** Ga naar `Settings` > `Wired Networks` > `LAN`. Klik op bewerken bij het netwerk (`Default` / `LAN`) en vink **IGMP Snooping AAN**.

### In het Standalone Access Point (EAP225 V2)

Omdat de EAP225 V2 te oud is voor de controller, draait deze los op IP-adres `192.168.1.31`. Na een fabrieksreset moeten de netwerken handmatig worden teruggezet:

1. **Browserblokkade omzeilen:** De oude firmware gebruikt TLS 1.0, wat moderne browsers blokkeren (`SSL_ERROR_UNSUPPORTED_VERSION`).
   - _Oplossing:_ Open de pagina in Google Chrome (`https://192.168.1.31`). Klik op een willekeurige lege plek op het waarschuwingsscherm en typ blindelings de cheatcode **`thisisunsafe`** op het toetsenbord. De browser laadt de pagina direct door naar het inlogscherm. Log in met `admin`/`admin`.
2. **Wifi handmatig opbouwen:** Ga naar `Wireless` > `Wireless Settings`. Gebruik de knop **`+ Add`** om de netwerken handmatig parallel in te richten aan de controller:
   - Voeg de juiste 2.4 GHz en 5 GHz SSID's en wachtwoorden toe (Security Mode: **WPA-PSK**).
   - Voeg `lidani-gasten` toe en vink onderaan **SSID Isolation** aan om de gasten handmatig af te schermen.
3. **Multicast:** De standalone firmware op deze oude V2 heeft geen actieve _Multicast-to-Unicast_ filteroptie in het menu. Dit betekent dat dit apparaat het multicast-verkeer voor de Google-speakers standaard al correct doorlaat.

---

## 4. Onderhoud & Beheerrichtlijnen

- **Centraal Wifi-beheer:** Wijzigingen in wifi-namen of wachtwoorden voor de nieuwere AP's doe je uitsluitend via de NAS-controller (`Settings` > `Wireless Networks`). De controller pusht dit automatisch. _Let op: Wijzigingen moeten handmatig ook op de standalone EAP225 V2 (`192.168.1.31`) via de Chrome-cheatcode worden doorgevoerd._
- **Firmware Updates:**
  - De EAP225 V5 and EAP245 V3 kunnen veilig via de controller-interface (onder `Devices`) worden geüpdatet.
  - De EAP225 V2 is 'End-of-Life' en heeft met versie `1.4.0` de laatst mogelijke update. **Probeer deze nooit te flashen met V5-firmware**, dit veroorzaakt een permanente crash (_brick_) van de hardware.
- **Eerste hulp bij herhaaldelijk wegvallen:** Mochten speakers na een netwerkwijziging of stroomstoring hun synchronisatie of stereokoppeling verliezen, start ze dan gecentraliseerd opnieuw op door de stekkers 10 seconden uit het stopcontact te halen. Ze halen dan geforceerd de juiste mDNS-tabellen op via de geoptimaliseerde access points.
