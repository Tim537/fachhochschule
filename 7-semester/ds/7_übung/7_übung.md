# Übung 7

## Aufgabe 1

### Aufgabenstellung

Geben Sie für folgende Anwendungsfälle jeweils geeignete Strategien zum Datentransport zwischen verschiedenen Systemen an (Granularität, Auslöser, Push oder Pull, Inkremente/Batch/Stream):

- **a)** In einer Abfüllanlage für Getränke sind die Maschinen mit zahlreichen Sensoren ausgerüstet. Die Sensordaten sollen in einem zentralen Leitstand zur Verfügung stehen, um den Betrieb der Anlage zu überwachen.
- **b)** Ein Adressdienstleister bietet die Möglichkeit, Kundenadressen abzugleichen und zu bereinigen.
- **c)** Ein Adressdienstleister bietet die Möglichkeit, Firmenadressen in einer bestimmten Branche abzugleichen und zu bereinigen.
- **d)** Ein Dienstleister löst IP-Adressen zu Geokoordinaten auf, z. B. `143.93.54.114` (`hochschule-trier.de`) zu den Koordinaten 49.76835 N, 6.62879 E.
- **e)** Eine Nachrichtenagentur bietet Abonnements von Nachrichten zu verschiedenen Themengebieten an, z. B. „Sport → Basketball → NBA“, „Wirtschaft → Börse Frankfurt“, „Politik → Nahost“ usw.

### Bearbeitung

| Anwendungsfall            | Granularität               | Auslöser                                     | Push oder Pull               | Inkremente / Batch / Stream |
| ------------------------- | -------------------------- | -------------------------------------------- | ---------------------------- | --------------------------- |
| a) Sensordaten            | Batches                    | Neu Daten werden in 100er Batches übertragen | Pull (bei kleinen ggf. Push) | Batches                     |
| b) Kundenadressen         | Einzelne Adressen          | Kundenanfrage                                | Pull                         | Inkremente                  |
| c) Firmenadressen         | Einzelne Adressen          | Kundenanfrage                                | Pull                         | Inkremente                  |
| d) IP-Geokoordinaten      | Einzelne Adressen          | Kundenanfrage                                | Pull                         | Batch                       |
| e) Nachrichtenabonnements | Mehrere Nachrichtenartikel | Erstellung von Nachrichten                   | Push                         | Stream                      |

## Aufgabe 2

### Aufgabenstellung

Unter der folgenden URL können Sie Messwerte zu den CPU-Temperaturen der Rechner `infbdt06` bis `infbdt11` abrufen:

```text
http://infbdt-monitor.hochschule-trier.de:9090/api/v1/query?query=ipmi_temperature_celsius%7bname=%20%27CPU1%20Temp%27%7d
```

Verschaffen Sie sich einen Überblick über die JSON-Datenstruktur, die Sie zurückgeliefert bekommen. Schreiben Sie ein Programm (oder ein Shellskript), das jede Minute diese Werte abruft und in der Form `(rechner, zeitstempel, temperatur)` in eine Datei schreibt. Beispiel aus dem Aufgabenblatt:

```text
infbdt12.hochschule-trier.de:9289    1795701623.753    38
infbdt13.hochschule-trier.de:9289    1795701623.753    32
infbdt14.hochschule-trier.de:9289    1795701623.753    34
```

### Hinweise

- Für den ersten Teil eignen sich `curl`, `json_pp` oder der Browser.
- Die Daten lassen sich mit `jq` extrahieren.
- Alternativ können Sie Python oder eine andere Sprache verwenden. Für Python nennt das Aufgabenblatt `requests` als HTTP-Client.

### Bearbeitung

#### JSON-Datenstruktur

#### Programm oder Shellskript

## Aufgabe 3

### Aufgabenstellung

Erweitern Sie Ihr Programm oder Skript aus der vorigen Aufgabe so, dass der Dateiname die aktuelle Zeit in der Form `templog-<YYYYMMDDHH>` enthält, also z. B. `templog-2026110714` für die Logeinträge vom 7.11.2026 von 14:00 bis 15:00 (ausschließlich).

### Hinweise

- Auf der Kommandozeile liefert `date +%Y%m%d%H` das passende Datumsformat.
- In Python können Sie die Methode `strftime` aus der Klasse `datetime.datetime` mit demselben Formatstring verwenden.

### Bearbeitung
