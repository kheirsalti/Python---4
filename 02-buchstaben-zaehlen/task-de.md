# Buchstaben zählen

Zähle mit einer `for`-Schleife, wie oft die Buchstaben `a`, `e` und `i` in einem eingegebenen Text vorkommen.

## Arbeitsauftrag

Arbeite in `buchstaben_zaehlen.py`. Die Texteingabe ist bereits vorbereitet.

- Wandle den eingegebenen Text **vor dem Zählen** mit `.lower()` in Kleinbuchstaben um. Groß- und Kleinbuchstaben sollen gemeinsam gezählt werden.
- Lege vor der Schleife für `a`, `e` und `i` jeweils einen eigenen Counter an, der bei `0` beginnt.
- Durchlaufe den Text mit einer `for`-Schleife und erhöhe bei einem Treffer den passenden Counter.
- Gib nach der Schleife die drei Ergebnisse mit einer Beschriftung aus.

Verwende zum Zählen die Schleife und deine Counter, ohne `.count()` zu verwenden.

## Hilfe

Ein String kann Zeichen für Zeichen durchlaufen werden. Überlege für jeden Buchstaben, welcher deiner Counter zu ihm gehört.

## Testfälle

Starte das Programm für jeden Test neu.

| Eingabe | Anzahl a | Anzahl e | Anzahl i |
| --- | --- | --- | --- |
| `Ameise` | 1 | 2 | 1 |
| `AEI aei` | 2 | 2 | 2 |
| `Hallo Anna` | 3 | 0 | 0 |
| `Python` | 0 | 0 | 0 |
| Leere Eingabe: nur Enter drücken | 0 | 0 | 0 |

## Fertig, wenn

- du den Text vor dem Zählen mit `.lower()` umwandelst
- eine `for`-Schleife und drei eigene Counter die Buchstaben zählen
- jeder Testfall die erwarteten Ergebnisse liefert
- jeder Counter einmal nach der Schleife beschriftet ausgegeben wird
