# Hoe werkt deze website? (Spiekbriefje)

Je hebt deze website gebouwd met **MkDocs**. Omdat je dit waarschijnlijk niet dagelijks gebruikt, vind je hier een simpele handleiding over hoe je zelf nieuwe pagina's schrijft en aanpast.

---

## Het basisprincipe: Geen knoppen, maar codes
In plaats van een programma zoals Word waarbij je op knoppen klikt voor **dikgedrukt** of *schuingedrukt*, typ je hier gewoon simpele leestekens. Dit noemen we **Markdown**. 

### Tekst opmaken
* Een hoofdkop maak je met één hekje: `# Mijn Hoofdkop`
* Een subkop maak je met twee hekjes: `## Mijn Subkop`
* Woorden **dikgedrukt** maken doe je zo: `**dikgedrukt**`
* Een lijstje met punten maak je met een sterretje en een spatie: `* Punt 1`

---

## Een nieuwe pagina toevoegen in 3 stappen

Wil je een nieuw technisch verslag toevoegen? Volg dan altijd deze drie stappen:

### 1. Maak een nieuw bestand aan
Maak in VS Code in de map `docs` een nieuw bestand aan dat eindigt op `.md`. 
* *Voorbeeld:* `ringleiding-aanleggen.md`. 
* Gebruik bij voorkeur kleine letters en geen spaties (gebruik een streepje `-` in plaats van een spatie).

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

| Loc | Adres |
| --- | --- |
| NS 2200 | 22 |
| Koploper | 44 |
```

---

## De website bekijken en online zetten

* **Lokaal testen:** Open de terminal onderin VS Code (`Ctrl + \``) en typ `mkdocs serve`. Je kunt je website nu live bekijken via `http://127.0.0.1:8000` in je browser. Elke wijziging die je opslaat, zie je direct.
* **Klaarmaken voor je webserver:** Typ in de terminal `mkdocs build`. MkDocs maakt nu een mapje genaamd `site`. De inhoud van dát mapje kun je zo op je webserver zetten.
