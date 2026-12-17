# Übung 9 – Apache Camel

[Aufgabenblatt](data-science-uebung-9.pdf) · [Beispieldaten](ds-camel-uebung10/src/main/resources/measurements.json#L1-L6) · Vorlesung „Daten- und Applikationsintegration“, Teil 1, Folien 32–35

**Eclipse** · Im Projekt `ds-camel-uebung10` zuerst `Aufgabe1` starten, dann `CamelExample` für die Aufgaben 2 und 3. Jeweils **Run As → Java Application** wählen.

## Aufgabe 1 – Messwerte nach Sensor aufteilen

<details>
<summary>Aufgabenstellung</summary>

Im beiliegenden ZIP-Archiv finden Sie ein Beispiel für ein Java-Projekt, welches die notwendigen
Abhängigkeiten für Apache Camel enthält. Das Projekt wird mit dem Buildsystem Maven gebaut,
welches insbesondere für das Beschaffen der Abhängigkeiten zuständig ist.

Sie können das Projekt in Eclipse mit "File → Import → Existing Maven Projects" importieren, in
IntelliJ oder VS Code sollten Sie das Projekt einfach mit "Open" öffnen können.

In dem Projekt ist eine Klasse `CamelExample` enthalten mit einer Route, die als Beispiel die
Standardeingabe auf die Standardausgabe kopiert.

Ändern Sie diese Klasse folgendermaßen ab:

- Statt der Standardeingabe soll die Datei `src/main/resources/measurements.json`
  zeilenweise eingelesen werden, die die Messwerte aus einer Industrieanlage symbolisieren
  soll. (Hinweis: Verwirrenderweise ist dafür nicht die "file"-Komponente von Camel
  zuständig, sondern "stream". Siehe Beispiel in den Vorlesungsfolien.)
- Die Messwerte sollen in zwei Dateien ausgegeben werden: die Druckmessungen nach
  `pressure.log`, die Temperaturmessungen nach `temperature.log`. Sie können die
  Messungen anhand von String-Suche nach den Schlüsselwörtern "pressure" und
  "temperature" unterscheiden.

</details>

- In [Aufgabe1.java (Z. 13–19)](ds-camel-uebung10/src/main/java/de/hstr/ds/camel/Aufgabe1.java#L13-L19) liest `stream:file` jede Zeile als Text. `choice()` wählt anhand des Sensornamens die Logdatei.
- **Pro Lauf** kommen 2 Zeilen in `pressure.log` und 3 in `temperature.log` hinzu. Wegen der [Endlosschleife (Z. 23–25)](ds-camel-uebung10/src/main/java/de/hstr/ds/camel/Aufgabe1.java#L23-L25) anschließend manuell stoppen.

## Aufgabe 2 – Warnungen ausgeben

<details>
<summary>Aufgabenstellung</summary>

Ändern Sie Ihr Programm aus Aufgabe 1 folgendermaßen ab:

- Erstellen Sie eine geeignete Java-Klasse `Measurement` mit den entsprechenden Feldern, um
  die Messwerte aus der vorigen Aufgabe zu verarbeiten. Wir arbeiten also nicht mehr auf
  Strings, sondern auf Geschäftsobjekten.
- Lassen Sie mit der Unmarshalling-Funktionalität von Camel (Beispiel auf den Folien) die
  Daten in Objekte dieses Typs einlesen.
- Erstellen Sie eine Methode `Measurement.isWarning()`, die dann wahr ausgibt, wenn der
  Druck größer als 5 oder die Temperatur größer als 50 ist.
- Die Messungen mit Warnungen sollen auf `stderr` ausgegeben werden.
- Um die Objekte auszugeben können Sie Marshalling nach JSON einsetzen (Beispiel mit
  XML auf den Vorlesungsfolien) oder Sie geben Ihren Geschäftsobjekten eine geeignete
  `toString`-Methode.

</details>

- Jackson wandelt jede JSON-Zeile in ein Objekt der Klasse [Measurement (Z. 3–7)](ds-camel-uebung10/src/main/java/de/hstr/ds/camel/Measurement.java#L3-L7) um.
- Der [OGNL-Filter (Z. 23–24)](ds-camel-uebung10/src/main/java/de/hstr/ds/camel/CamelExample.java#L23-L24) ruft über `request.body.warning` die Methode [isWarning() (Z. 25–28)](ds-camel-uebung10/src/main/java/de/hstr/ds/camel/Measurement.java#L25-L28) auf. Sie liefert `true` bei Druck > 5 oder Temperatur > 50.
- **Zwei Warnungen** erscheinen als [JSON auf `stderr` (Z. 25–27)](ds-camel-uebung10/src/main/java/de/hstr/ds/camel/CamelExample.java#L25-L27) – Temperatur 55,2 und Druck 5,3.

## Aufgabe 3 – Bei `STOP` beenden

<details>
<summary>Aufgabenstellung</summary>

Im Beispielprogramm steht eine Endlosschleife am Ende. Überlegen Sie sich, wie Sie aus der
Camel-Route signalisieren könnten, dass die Bearbeitung endet und Camel sowie das gesamte
Hauptprogramm beendet werden soll.

Die Bearbeitung soll enden, wenn in der Eingabedatei statt eines JSON-Datensatzes eine Zeile mit
dem einzigen Inhalt "STOP" steht. Erweitern Sie die Beispieldaten entsprechend und testen Sie, ob
Ihr Programm endet.

Hinweise:

- Sie müssen offensichtlich das "STOP" überprüfen, bevor das Unmarshalling von JSON
  geschieht, da dieses sonst in einen Fehler laufen würde.
- Sie benötigen eine Möglichkeit, aus der Route heraus Zustand zu verändern, den das
  Hauptprogramm in der Warteschleife am Ende auswerten kann. Dazu können Sie ein Objekt
  eines geeigneten Typs verwenden, etwa `AtomicInteger` oder `CountDownLatch`.
- Aus der Route heraus Methoden aufrufen funktioniert mit `bean()`.
- Den `CamelContext` können Sie mit `shutdown()` beenden.

</details>

- [Zeile 6](ds-camel-uebung10/src/main/resources/measurements.json#L6) enthält nur `STOP`. Weil das kein JSON ist, prüft [CamelExample.java (Z. 17–22)](ds-camel-uebung10/src/main/java/de/hstr/ds/camel/CamelExample.java#L17-L22) die Zeile vor `unmarshal()`.
- `countDown()` setzt den Zähler des [CountDownLatch (Z. 12)](ds-camel-uebung10/src/main/java/de/hstr/ds/camel/CamelExample.java#L12) von 1 auf 0. Damit ignoriert die Route weitere Messwerte.
- Bei 0 kehrt `await()` zurück und das [Hauptprogramm (Z. 30–32)](ds-camel-uebung10/src/main/java/de/hstr/ds/camel/CamelExample.java#L30-L32) beendet Camel mit `shutdown()`. **Exitcode 0** im Test.
