# Home Assistant Dashboard

## Inleiding

Het Home Assistant-dashboard is bedoeld als de centrale gebruikersinterface voor de bediening van de smart-home-installatie.

Het dashboard toont bij voorkeur alleen de entiteiten die nodig zijn voor dagelijks gebruik.

Technische entiteiten worden zoveel mogelijk op de achtergrond gehouden.

---

## Centrale entiteiten

Wanneer een apparaat gebruikmaakt van meerdere onderliggende systemen, wordt waar mogelijk één centrale Template Light of andere centrale entiteit gebruikt.

Bijvoorbeeld voor de keukenhanglamp:

    light.hanglamp_keuken

Deze entiteit vormt de centrale bediening op het dashboard.

De onderliggende entiteiten zijn:

    light.newkaku_005ee400_3

en:

    light.hanglamp_keuken_ics2000

Deze worden gebruikt voor respectievelijk status en bediening.

---

## Doel van het dashboard

Het dashboard moet:

- overzichtelijk zijn;
- eenvoudig te bedienen zijn;
- zo weinig mogelijk technische details tonen;
- de centrale entiteiten gebruiken;
- waar mogelijk de actuele status tonen.

Technische configuratie en probleemoplossing worden buiten het dashboard gedocumenteerd.
