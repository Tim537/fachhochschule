# Mastertestplan für IntakeDAV

## Mastertestplan nach ISTQB

### Testziele

Es soll getestet werden

- Nutzer (per Hochschul-Account/Shibboleth, Email-Code, oder GitHub Account)
- Stations-Login (Kasse, Rückgabe, Küche, Ausgabe, Backoffice, Dashboard)

ob mit gültigen Zugangsdaten Zugriff auf die für den jeweiligen Login geschützte Bereiche und Daten gewährt werden und Anmeldeversuche mit ungültigen Zugangsdaten abweist.
Nach einer abmeldung soll erst nach einem Login wieder Zugriff auf die geschützten Bereiche möglich sein.

### Testvorgehensweise

Testsystem über Hochschul-VPN erreichbar: https://intakedav-test.hochschule-trier.de/#/login

Für jeden vorgesehenen Anmeldeweg prüfen wir die erfolgreiche und die abgewiesene Anmeldung. Für jeden Stationszugang vergleichen wir die erreichbaren Bereiche und Daten mit den erwarteten Berechtigungen. Nach dem Logout rufen wir einen zuvor zugänglichen geschützten Bereich erneut auf und prüfen, ob der Zugriff bis zur erneuten erfolgreichen Anmeldung gesperrt bleibt. Die Ergebnisse halten wir je Anmeldeweg und Stationszugang fest.

### Teststrategie

Wir testen vorrangig Fehler, die unberechtigten Zugriff ermöglichen, einem Stationszugang falsche Berechtigungen geben oder geschützte Bereiche nach der Abmeldung zugänglich lassen. Die Strategie umfasst alle vorgesehenen Nutzeranmeldewege und Stationszugänge. Als Grundlage für die Bewertung dienen die jeweils erwarteten Berechtigungen.

### Testmittel

#### Testkonzept

Was genau prüfen wir? Womit prüfen wir? Was erwarten wir?

- Wir prüfen einen erfolgreichen Login mittels Shibboleth, E-Mail-Code, GitHub und der 6 Stationszugänge und erwarten das die jeweiligen Zugänge die vorgesehenen Bereiche und Daten zugänglich machen
- Wir prüfen einen fehlgeschlagenen Login mittels Shibboleth, E-Mail-Code, GitHub und der 6 Stationszugänge und erwarten das die geschützten Bereiche und Daten nicht zugänglich werden
- Wir prüfen ob die 6 Stationszugänge nur ihre jeweiligen Bereiche zugänglich machen und die anderen Stationsbereiche und Daten geschützt halten
- Wir prüfen den Logout jeder zuvor aufgebauten Sitzung ob bei erneutem Aufrufen des geschützten Bereichs oder Daten eine Neuanmeldung notwendig ist

#### Testzeitplan

#### Eingangs- und Endekriterien für Teststufen

#### Risikoverzeichnis

## Was kommt als nächstes

- Testüberwachung und -steuerung
- Testanalyse

Was? Wie? Wo? Wann?
