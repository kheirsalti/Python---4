# Zahlenraten

Gestern endete euer Spiel nach einem Tipp. Heute soll es so lange weiterlaufen, bis die richtige Zahl gefunden wurde.

## Arbeitsauftrag

Erstelle selbst `zahlenraten.py` in diesem Aufgabenordner und schreibe das Spiel neu.

- Lege eine Geheimzahl zwischen 1 und 20 fest. Sie bleibt während des Spiels gleich.
- Begrüße die spielende Person und nenne den Zahlenbereich, ohne die Geheimzahl zu verraten.
- Frage nach einem Tipp. Gib je nach Vergleich `Zu klein!`, `Zu groß!` oder `Richtig geraten!` aus.
- Nach einem zu kleinen oder zu großen Tipp wird erneut gefragt. Verwende für die Wiederholung eine `while`-Schleife.
- Sobald die Zahl gefunden wurde, endet das Spiel.

## Teste dein Spiel

Lege zum Testen die Geheimzahl `13` fest. Gib diese Tipps nacheinander im selben Spiel ein:

| Tipp | Rückmeldung | Danach |
| --- | --- | --- |
| `8` | `Zu klein!` | Erneut nach einem Tipp fragen |
| `17` | `Zu groß!` | Erneut nach einem Tipp fragen |
| `13` | `Richtig geraten!` | Spiel beenden |

Starte das Spiel außerdem neu und tippe direkt `13`. Auch dann soll es nach der Erfolgsmeldung enden.

## Fertig, wenn

- kleinere, größere und gleiche Tipps die passende Rückmeldung auslösen
- im selben Spiel mehrere Tipps möglich sind
- das Spiel beim Treffer endet

## Bonus: Versuche zählen

Zähle die Tipps und gib nach dem Treffer die Anzahl der Versuche aus. Der richtige Tipp zählt mit: Bei `8`, `17`, `13` sind es drei Versuche.

Wenn du gestern bereits eine zufällige Geheimzahl verwendet hast, kannst du diese Idee auch hier verwenden. Die Geheimzahl wird pro Spiel nur einmal festgelegt.
