+++
title = "SCD41 · CO₂, Temperatur, Luftfeuchte"
weight = 1
+++

Der **SCD41** von Sensirion misst CO₂ in ppm (parts per million), Temperatur und relative Luftfeuchte in einem einzigen Bauteil. Anders als die billigeren CO₂-"Sensoren" auf VOC-Basis (z. B. **SCD40** oder reine Gassensoren) misst der SCD41 CO₂ direkt mit einem optischen Verfahren (NDIR) — nur der SCD41 liefert die echten Werte, die der Messknoten braucht.

{{% notice style="info" title="Was du am Ende hast" %}}
- Der SCD41 ist über I²C angeschlossen und liefert alle 5 Sekunden einen neuen Messwert.
- `scd41.py` stellt die Funktionen `start()`, `bereit()` und `lesen()` bereit, die genauso funktionieren wie `helligkeit()` & Co. aus `hardware.py`.
- Du kannst CO₂, Temperatur und Luftfeuchte in der Shell mitverfolgen.
{{% /notice %}}

## Anschluss

| Bauteil | Anschluss |
|---------|-----------|
| SCD41 VDD | 3V3 |
| SCD41 GND | GND |
| SCD41 SDA | **GP4** |
| SCD41 SCL | **GP5** |

Vier Kabel, keine Widerstände nötig (der SCD41 hat eigene Pull-ups auf dem Breakout). I²C-Adresse: **0x62**. Dieselben Pins (GP4/GP5) teilt sich der SCD41 mit einem eventuellen OLED-Display aus [MicroPython-Boards]({{% relref "werkzeuge/micropython-boards" %}}) — beide Geräte können gleichzeitig am selben I²C-Bus hängen, da jedes seine eigene Adresse hat.

## `scd41.py`

```python
# scd41.py – CO2 (ppm), Temperatur (°C), Luftfeuchte (%) über I2C
from machine import Pin, I2C
import time

_ADR = 0x62
_i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)


def _crc8(daten):
    """Sensirion-Prüfsumme: Polynom 0x31, Startwert 0xFF."""
    crc = 0xFF
    for b in daten:
        crc ^= b
        for _ in range(8):
            if crc & 0x80:
                crc = ((crc << 1) ^ 0x31) & 0xFF
            else:
                crc = (crc << 1) & 0xFF
    return crc


def _senden(befehl):
    _i2c.writeto(_ADR, bytes([befehl >> 8, befehl & 0xFF]))


def start():
    """Periodische Messung starten. Einmal nach dem Einschalten aufrufen."""
    _senden(0x21B1)


def bereit():
    """True, wenn ein neuer Messwert abholbereit ist (etwa alle 5 s)."""
    _senden(0xE4B8)
    time.sleep_ms(1)
    antwort = _i2c.readfrom(_ADR, 3)
    if _crc8(antwort[0:2]) != antwort[2]:
        return False
    return (antwort[0] << 8 | antwort[1]) & 0x07FF != 0


def lesen():
    """(co2_ppm, temperatur_c, luftfeuchte_prozent) oder None bei Übertragungsfehler."""
    _senden(0xEC05)
    time.sleep_ms(1)
    antwort = _i2c.readfrom(_ADR, 9)
    for i in range(0, 9, 3):
        if _crc8(antwort[i:i + 2]) != antwort[i + 2]:
            return None
    roh_co2 = antwort[0] << 8 | antwort[1]
    roh_temp = antwort[3] << 8 | antwort[4]
    roh_feuchte = antwort[6] << 8 | antwort[7]
    co2 = roh_co2
    temperatur = -45 + 175 * roh_temp / 65536
    feuchte = 100 * roh_feuchte / 65536
    return co2, round(temperatur, 1), round(feuchte, 1)
```

Jeder gelesene Wert kommt mit einer **Prüfsumme** (CRC), die `_crc8` nachrechnet. Stimmt sie nicht, war die Übertragung gestört — `lesen()` gibt dann `None` statt falscher Zahlen zurück. Immer erst `bereit()` prüfen, bevor `lesen()` aufgerufen wird: Vor der ersten Messung (ca. 5 s nach `start()`) und zwischen zwei Messungen liegen noch keine neuen Daten bereit.

## Ausprobieren

```python
from scd41 import start, bereit, lesen
import time

start()
while True:
    if bereit():
        ergebnis = lesen()
        if ergebnis:
            co2, temperatur, feuchte = ergebnis
            print(co2, "ppm ·", temperatur, "°C ·", feuchte, "%")
    time.sleep_ms(200)
```

{{% expand title="Fehlerbehebung" %}}
- **`OSError: [Errno 19] ENODEV`** beim Verbinden: SDA/SCL vertauscht oder nicht verbunden. Prüfen mit `print(I2C(0, sda=Pin(4), scl=Pin(5)).scan())` — es muss `[98]` erscheinen (0x62 in dezimal).
- **`bereit()` bleibt dauerhaft `False`:** `start()` vergessen, oder der Sensor wurde gerade erst eingeschaltet (erste Messung dauert ~5 s).
- **CO₂-Wert bleibt bei ca. 420 ppm, egal was passiert:** Das ist der Wert für normale Außenluft — der Sensor funktioniert, aber die Umgebung ist (noch) nicht gemessen worden, oder der Sensor steht direkt im Luftzug eines offenen Fensters.
- **`lesen()` liefert öfter `None`:** lange Kabel oder Störungen auf dem I²C-Bus. Kabel kürzen oder die Pull-up-Widerstände (meist schon auf dem Breakout) prüfen.
{{% /expand %}}

## Was die Zahlen bedeuten

Die CO₂-Konzentration in Innenräumen gilt laut Umweltbundesamt bis **1000 ppm** als gut, ab **2000 ppm** als deutlich erhöht. Dazwischen (**1000–2000 ppm**) wird gelüftet. Das ist genau die Einteilung, die der Messknoten in [P2 Woche 3]({{% relref "projekte/p2-raumklima/woche-03-loeten-review" %}}) als Ampel umsetzt.

## Zum Weiterlesen

- [Sensirion SCD41-Produktseite](https://sensirion.com/products/catalog/SCD41/) (Englisch): Datenblatt und Messbereich (400–5000 ppm) des Herstellers.
