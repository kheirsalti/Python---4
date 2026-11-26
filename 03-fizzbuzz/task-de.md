# FizzBuzz

FizzBuzz ist ein bekanntes Programmierrätsel, das auch als einfache Aufgabe in Bewerbungsgesprächen eingesetzt wurde. Hier verbindest du eine `for`-Schleife mit Modulo und `if/elif/else`.

## Arbeitsauftrag

Arbeite in `fizzbuzz.py`. Durchlaufe die Zahlen von 1 bis einschließlich 100 mit einer `for`-Schleife. Gib für jede Zahl genau eine Zeile aus:

- Ist die Zahl durch **3 und 5** teilbar, gib `FizzBuzz` aus.
- Ist sie nur durch **3** teilbar, gib `Fizz` aus.
- Ist sie nur durch **5** teilbar, gib `Buzz` aus.
- Sonst gib die Zahl selbst aus.

## Hilfe

- Mit `%` kannst du prüfen, ob bei einer Division ein Rest bleibt.
- Eine Zahl wie `15` erfüllt mehrere Prüfungen. Überlege deshalb, welche Bedingung zuerst geprüft werden muss.
- Verbinde zwei Bedingungen bei Bedarf mit `and`.

## Teste dein Programm

Die Ausgabe beginnt so:

```text
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

Prüfe außerdem: Für `30` erscheint `FizzBuzz`, für `98` die Zahl `98`, für `99` erscheint `Fizz` und für `100` erscheint `Buzz`.

## Fertig, wenn

- die Zahlen von 1 bis einschließlich 100 durchlaufen werden
- insgesamt genau 100 Ergebniszeilen entstehen
- pro Zahl genau eine der vier Möglichkeiten ausgegeben wird
- die gemeinsamen Vielfachen von 3 und 5 als `FizzBuzz` erscheinen
