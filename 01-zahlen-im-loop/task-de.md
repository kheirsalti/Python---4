# Zahlen im Loop

Übe `for` und `range()`. Arbeite in `zahlen_im_loop.py` und ergänze die Teile nacheinander. Die Ergebnisse der vorherigen Teile sollen erhalten bleiben.

## 1. Zahlen ausgeben

Gib mit einer `for`-Schleife alle Zahlen von 1 bis einschließlich 20 aus, jede in einer eigenen Zeile. Gib danach einmal `Fertig!` aus.

## 2. Zahlen multiplizieren

Multipliziere mit einer weiteren `for`-Schleife alle Zahlen von 1 bis einschließlich 20 miteinander (`1 * 2 * 3 * ... * 20`). Gib das Ergebnis nach der Schleife beschriftet aus.

## 3. Teilbare Zahlen zählen und addieren

Durchlaufe die Zahlen von 1 bis einschließlich 20 noch einmal. Berücksichtige diesmal nur die Zahlen, die ohne Rest durch 4 teilbar sind:

- Zähle, wie viele dieser Zahlen es gibt.
- Berechne ihre Summe.
- Gib Anzahl und Summe nach der Schleife beschriftet aus.

Berechne die Ergebnisse mit Schleifen, ohne sie fest einzutragen oder `sum()` zu verwenden.

## Hilfe

- Bei `range()` gehört die obere Grenze nicht dazu.
- Lege die Variablen für Produkt, Summe und Counter vor der jeweiligen Schleife an.
- Überlege beim Multiplizieren, welchen Startwert dein Produkt braucht. Was würde passieren, wenn du mit `0` beginnst?
- Modulo `%` liefert den Rest einer Division. Zum Beispiel ergibt `18 % 6` den Wert `0`.

## Teste dein Programm

| Teil | Erwartetes Ergebnis |
| --- | --- |
| 1 | Zahlen 1 bis 20, danach einmal `Fertig!` |
| 2 | Produkt: `2432902008176640000` |
| 3 | Anzahl: `5`, Summe: `60` |

## Fertig, wenn

- alle drei Teile mit `for`-Schleifen funktionieren
- die 20 in jedem Zahlenbereich enthalten ist
- die berechneten Ergebnisse zu den Testwerten passen
- die Zusammenfassungen jeweils nach der Schleife erscheinen
