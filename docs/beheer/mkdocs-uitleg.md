# Hoe werkt deze website? (Spiekbriefje)

Je hebt deze website gebouwd met **MkDocs**. Omdat je dit waarschijnlijk niet dagelijks gebruikt, vind je hier een simpele handleiding over hoe je zelf nieuwe pagina's schrijft en aanpast.

---

## Het basisprincipe: Geen knoppen, maar codes

In plaats van een programma zoals Word waarbij je op knoppen klikt voor **dikgedrukt** of _schuingedrukt_, typ je hier gewoon simpele leestekens. Dit noemen we **Markdown**.

### Tekst opmaken

- Een hoofdkop maak je met één hekje: `# Mijn Hoofdkop`
- Een subkop maak je met twee hekjes: `## Mijn Subkop`
- Woorden **dikgedrukt** maken doe je zo: `**dikgedrukt**`
- Een lijstje met punten maak je met een sterretje/streepje en een spatie: `- Punt 1`

---

## Een nieuwe pagina toevoegen in 3 stappen

Wil je een nieuw technisch verslag toevoegen? Volg dan altijd deze drie stappen:

### 1. Maak een nieuw bestand aan

Maak in VS Code in de map `docs` een nieuw bestand aan dat eindigt op `.md`.

- _Voorbeeld:_ `ringleiding-aanleggen.md`.
- Gebruik bij voorkeur kleine letters en geen spaties (gebruik een streepje `-` in plaats van een spatie).

### 2. Zet de pagina in het menu

Open het bestand `mkdocs.yml`. Dit is de 'baas' van je website. Scroll naar onderen naar het kopje `nav:` en voeg je nieuwe pagina toe op de plek waar jij hem wilt hebben:

```yaml
- Mijn Ringleiding: ringleiding-aanleggen.md
```

### 3. Typ je verhaal

Open je nieuwe `.md` bestand en begin met typen!

---

## Handige extra's voor modelspoorders

### 1. Een gekleurd waarschuwingsblok (Admonition)

Wil je jezelf ergens heel hard voor waarschuwen? Gebruik dan een 'danger' of 'info' blok. Je typt het zo (let op de 4 spaties bij de tweede regel!):

```markdown
!!! danger "Let op!"
Sluit de DCC-centrale nooit aan terwijl de computer nog opstart!
```

### 2. Een codeblok (voor Arduino)

Als je een stukje computercode of een commando wilt laten zien zonder dat de website er rare dingen mee doet, zet je er drie 'backticks' (accenten die naar links wijzen: \` ) boven en onder:

````markdown
```cpp
// Dit is Arduino code
void setup() {
  Serial.begin(115200);
}
```
````

### 3. Een tabel maken

Tabellen maken doe je heel simpel met het verticale streepje (`|`), dat meestal boven je Enter-toets of naast de Z zit:

```markdown
| Loc      | Adres |
| -------- | ----- |
| NS 2200  | 22    |
| Koploper | 44    |
```

### 4. Hyperlinks en bestanden koppelen

Om een link te maken naar een website of een lokaal opgeslagen bestand (zoals een PDF-handleiding), gebruik je de combinatie van **rechte haken** `[ ]` en **ronde haken** `( )`.

Er mag _geen spatie_ tussen de haken staan: `[tekst](link)`.

- **Link naar een website:**
  ```markdown
  [Bekijk de DCC-EX website](https://dcc-ex.com)
  ```
- **Link naar een PDF-handleiding (met emoji):**
  Zorg dat de PDF in je `assets`-map staat. Je kunt er een leuke emoji voor zetten:
  ```markdown
  - 📄 [Handleiding PCA9685 Driver (PDF)](assets/docs/handleiding-pca9685.pdf)
  ```

---

## De website bekijken en online zetten

- **Lokaal testen op je pc:**
  Open de terminal onderin VS Code (`Ctrl + \``) en typ `mkdocs serve`. Je kunt je website nu live bekijken via `http://127.0.0.1:8000` of `http://localhost:8000` in je browser. Elke wijziging die je opslaat, zie je daar direct verschijnen.

- **In 1 keer bouwen en uploaden naar de Synology NAS:**
  Als je klaar bent met typen, wil je de website natuurlijk bijwerken op de server, zodat je er vanaf alle tablets en computers bij kunt. Hiervoor is een gecombineerd snelcommando aangemaakt.

  Sluit de lokale testserver af (met `Ctrl + C`) en typ simpelweg:

  ```bash
  uploadsite
  ```

### Wat gebeurt er als je dit intypt?

1. Je computer voert automatisch `mkdocs build` uit om de allernieuwste pagina's en tabellen te genereren.
2. Als de bouw zonder fouten slaagt, start de terminal direct de beveiligde verbinding (`scp`) met je NAS op poort 80/443.
3. Vul je NAS-wachtwoord in wanneer de terminal erom vraagt. De site staat binnen een paar seconden live op `http://192.168.1`.

### uploadsite aanmaken

Dit commando is aangemaakt m.b.v. onderstaande code die uitgevoerd moet worden in de terminal:

```bash
echo "alias uploadsite='mkdocs build && scp -r ./site/* JOUW_NAS_GEBRUIKERSNAAM@192.168.1.250:/volume1/web/docs/'" >> ~/.zshrc && source ~/.zshrc
```
