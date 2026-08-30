# Frigate + Tapo C220 Setup Documentatie

Deze documentatie legt jouw volledige werkende setup vast: twee Tapo C220 camera’s, Frigate 0.12 op Synology DS220+, RTSP‑streams, 24/7 recording zonder detectie, en toegang tot recordings via Linux Mint.

---

## 1. Overzicht van de installatie

- **NAS:** Synology DS220+
- **Software:** Frigate 0.12.0 (GHCR image)
- **Container:** Synology Container Manager
- **Camera’s:** 2× TP‑Link Tapo C220
- **Opslag:** 24/7 recording naar NAS (MP4‑segmenten van 10 seconden)
- **Detectie:** Uitgeschakeld
- **Doel:** Zuivere opname zonder AI, zonder motion events, zonder cloud

---

## 2. Mapstructuur op de NAS

Frigate gebruikt de volgende structuur:

```
/docker/frigate/
    config/
        config.yml
    recordings/
        <camera-naam>/
            <YYYY-MM-DD>/
                <HH>/
                    <MM>.mp4
```

- **config.yml** bevat alle instellingen
- **recordings/** bevat alle MP4‑segmenten

---

## 3. Frigate configuratie (config.yml)

### 3.1 Basisconfiguratie

```yaml
mqtt:
  enabled: false

detect:
  enabled: false

record:
  enabled: true
  retain:
    days: 30
    mode: all
  events:
    retain:
      default: 0

ffmpeg:
  output_args:
    record: preset-record-generic-audio-aac
```

### 3.2 Camera‑instellingen

```yaml
cameras:
  camera_1:
    ffmpeg:
      inputs:
        - path: rtsp://<user>:<pass>@192.168.1.200:554/stream1
          roles:
            - record

  camera_2:
    ffmpeg:
      inputs:
        - path: rtsp://<user>:<pass>@192.168.1.201:554/stream1
          roles:
            - record
```

**Belangrijk:** De cameranaam (`camera_1`, `camera_2`) bepaalt de mapnaam in `recordings/`.

---

## 4. Container‑instellingen (Synology DSM)

### 4.1 Volumes

| Container‑pad               | NAS‑pad                             | Type   |
| --------------------------- | ----------------------------------- | ------ |
| `/config/config.yml`        | `/docker/frigate/config/config.yml` | File   |
| `/media/frigate/recordings` | `/docker/frigate/recordings`        | Folder |

### 4.2 Poorten

| Container | Host |
| --------- | ---- |
| 5000      | 5050 |
| 1984      | 1984 |

### 4.3 Image

```
ghcr.io/blakeblackshear/frigate:0.12.0
```

---

## 5. RTSP‑instellingen Tapo C220

### 5.1 RTSP activeren

In de Tapo‑app:

1. Instellingen
2. Geavanceerde instellingen
3. **Camera‑instellingen**
4. **Streaminstellingen**
5. RTSP inschakelen

### 5.2 RTSP‑URL

```
rtsp://<user>:<pass>@<camera-ip>:554/stream1
```

---

## 6. Recording‑gedrag

- Frigate maakt **MP4‑segmenten van 10 seconden**
- Segmentduur is **niet instelbaar** in 0.12
- Playback werkt automatisch in Frigate
- VLC kan alle segmenten achter elkaar afspelen

---

## 7. Toegang tot recordings via Linux Mint

### 7.1 SMB‑share openen

In Nemo:

1. **Netwerk**
2. Synology NAS selecteren
3. Inloggen
4. Map `docker/frigate/recordings` openen

### 7.2 Bladwijzer maken

- Ga naar recordings‑map
- **Ctrl + D** of Rechtsklik → _Toevoegen aan bladwijzers_

### 7.3 Afspelen in VLC

- Selecteer MP4’s → Rechtsklik → _Openen met VLC_
- Of VLC → _Media → Open map_ → recordings‑map

---

## 8. Frigate UI gebruiken op Android

### 8.1 Browser

Open:

```
http://<NAS-IP>:5050
```

### 8.2 Live‑view via go2rtc

```
http://<NAS-IP>:1984
```

### 8.3 Recordings bekijken

Gebruik:

- **Synology DS File**
- **X-plore File Manager**
- **VLC voor Android**

---

## 9. Bekende beperkingen

- Tapo‑logo is **niet uit te zetten**
- Segmentduur (10s) is **niet aanpasbaar**
- Frigate timeline‑overlay ligt **over de video**
- go2rtc kan **geen recordings** afspelen

---

## 10. Tips voor toekomstig onderhoud

- Cameranamen kun je veilig wijzigen in `config.yml`
- Retentie aanpassen via `record.retain.days`
- Nieuwe camera toevoegen door extra blok onder `cameras:`
- VLC gebruiken voor lange playback

---

## 11. Versies

- Frigate: **0.12.0**
- Tapo C220 firmware: afhankelijk van camera
- Synology DSM: 7.x

---

## 12. Contact / Troubleshooting

Gebruik deze documentatie als basis voor:

- nieuwe camera’s
- migratie naar andere NAS
- upgrade naar Frigate 0.13/0.14
- playback‑optimalisatie

---
