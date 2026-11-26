# Tagesaufgaben – Schleifen

[English](README_en.md)

Bearbeitet die Aufgaben in dieser Reihenfolge. Ihr beginnt mit `for`-Schleifen und verwendet danach `while`, um Eingaben zu wiederholen.

1. **Zahlen im Loop:** Zahlen ausgeben, Produkte und Summen berechnen und Treffer zählen. [Deutsch](01-zahlen-im-loop/task-de.md) · [English](01-zahlen-im-loop/task-en.md)
2. **Buchstaben zählen:** Einen Text durchlaufen und mit mehreren Countern Buchstaben zählen. [Deutsch](02-buchstaben-zaehlen/task-de.md) · [English](02-buchstaben-zaehlen/task-en.md)
3. **FizzBuzz:** Eine `for`-Schleife mit Modulo und Entscheidungen verbinden. [Deutsch](03-fizzbuzz/task-de.md) · [English](03-fizzbuzz/task-en.md)
4. **Zahlenraten:** So lange weiterraten, bis die richtige Zahl gefunden wurde. [Deutsch](04-zahlenraten/task-de.md) · [English](04-zahlenraten/task-en.md)
5. **Mini-Kiosk:** Ein wiederholtes Menü und einen Gesamtpreis programmieren. [Deutsch](while-kiosk/README.md) · [English](while-kiosk/README_en.md)

Arbeitet in den Python-Dateien der jeweiligen Aufgabenordner. Erstellt für Aufgabe 4 selbst `zahlenraten.py` und für Aufgabe 5 selbst `kiosk.py`.

Öffnet zum Testen ein WSL-Terminal im jeweiligen Aufgabenordner und startet das Programm mit `python3 <dateiname>.py`. Ersetzt `<dateiname>` durch den Namen eurer Datei.

## Heute wichtig

- Bei `range()` gehört die obere Grenze nicht zur Zahlenfolge.
- Counter, Summen und Produkte, die über mehrere Durchläufe erhalten bleiben sollen, werden vor der Schleife angelegt.
- Achtet darauf, welche Ausgaben innerhalb und welche nach der Schleife stehen.
- Im Ordner [unterricht](unterricht/README.md) findet ihr die Beispiele aus dem Live-Coding.

## Arbeitsablauf

Öffnet das WSL-Terminal und ersetzt `<URL-des-Repositories>` durch die URL eures GitHub-Repositories:

```bash
git clone <URL-des-Repositories> ILP-23
cd ILP-23
git switch solution
code .
```

Der Branch `solution` ist bereits vorbereitet. Löst dort eure Aufgaben in VS Code und testet eure Programme im WSL-Terminal.

Speichert am Ende eure Dateien und pusht die Ergebnisse aus dem Repository-Ordner auf den Branch `solution`:

```bash
git add .
git commit -m "Tagesaufgabe"
git push -u origin solution
```
