# Dashboard: Documentatie Beheer

Welkom bij het controlepaneel van je centrale documentatiewebsite. Deze sectie helpt je herinneren hoe het systeem technisch in elkaar steekt, welke softwareversies er draaien en hoe je nieuwe wijzigingen doorvoert.

### 📖 Instructies & Handleidingen

- **[Hoe werkt MkDocs? (Spiekbriefje)](mkdocs-uitleg.md)**: De basisregels van Markdown, het uitbreiden van het menu en het invoegen van media.

---

### 💻 Systeemongeving & Status

| Component              | Platform / Techniek                | Status / Locatie                   |
| :--------------------- | :--------------------------------- | :--------------------------------- |
| **Code Editor**        | VS Code (Native Systeempakket)     | 🟢 Actief (zonder Sandbox/Flatpak) |
| **Terminal Shell**     | Zsh + Oh My Zsh                    | 🟢 Actief                          |
| **Python Omgeving**    | Lokale Virtuele Omgeving (`.venv`) | 🟢 Geconfigureerd in projectmap    |
| **Huisvesting (Host)** | Synology NAS (Web Station)         | 🟡 Inrichting volgt                |

---

### 🚀 Snel aan de slag (De 2 belangrijkste stappen)

1. **Lokaal testen:**
   Zorg dat je virtuele omgeving geactiveerd is (`source .venv/bin/activate`) en start de testomgeving via:
   ```bash
   mkdocs serve
   ```
2. **Definitief bouwen:**
   Ben je klaar met schrijven en wil je de bestanden genereren voor je Synology NAS? Bouw de site met:
   ```bash
   mkdocs build
   ```
   _De kant-en-klare websitebestanden verschijnen daarna in de map `site/`._
