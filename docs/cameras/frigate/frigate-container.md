# Container settings (volledige backup)

Dit bestand beschrijft de container zoals hij is aangemaakt in Synology Container Manager.

```yaml
version: "3.9"
services:
  frigate:
    container_name: frigate
    image: ghcr.io/blakeblackshear/frigate:0.12.0
    privileged: true
    restart: unless-stopped

    # Cruciaal voor Synology + GHCR
    platform: linux/amd64
    pull_policy: always
    shm_size: "256mb"

    ports:
      - "5050:5000"
      - "8554:8554"
      - "8555:8555"

    volumes:
      - /etc/localtime:/etc/localtime:ro
      - /volume1/docker/frigate/config:/config
      - /volume1/docker/frigate/storage:/media/frigate
```

![De gebruikte Frigate container/project setup](../assets/images/frigate-container-yaml.png)
