# Frigate config.yml (volledige backup)

Dit is de exacte configuratie zoals gebruikt in de werkende installatie.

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

cameras:
  tapo_camera_huiskamer:
    ffmpeg:
      inputs:
        - path: rtsp://nasuser:tapo1234@192.168.1.200:554/stream1
          roles: [record]

  tapo_camera_keuken:
    ffmpeg:
      inputs:
        - path: rtsp://nasuser:tapo1234@192.168.1.201:554/stream1
          roles: [record]
```

![De gebruikte Frigate config](../assets/images/frigate-config-yml.png)
