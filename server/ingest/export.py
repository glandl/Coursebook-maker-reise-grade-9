"""Nightly export: a consistent copy of the database plus CSV files.

Run from the host, e.g. by cron:
    docker compose run --rm ingest python export.py

Writes to EXPORT_DIR (./export on the host):
    raumklima.db      complete SQLite copy (for P4: SQL at home)
    messwerte.csv     all readings (for P5 and spreadsheets)
"""

import csv
import os
import sqlite3

QUELLE = os.environ.get("DB_PATH", "/data/raumklima.db")
ZIEL = os.environ.get("EXPORT_DIR", "/export")


def exportieren(quelle=QUELLE, ziel=ZIEL):
    os.makedirs(ziel, exist_ok=True)
    kopie_pfad = os.path.join(ziel, "raumklima.db")
    tmp = kopie_pfad + ".tmp"

    src = sqlite3.connect(quelle)
    dst = sqlite3.connect(tmp)
    src.backup(dst)  # consistent even while ingest is writing
    dst.execute("PRAGMA journal_mode=DELETE")  # one self-contained file
    dst.execute("DROP TABLE IF EXISTS verworfen")  # debugging data stays on the server
    dst.commit()
    dst.execute("VACUUM")

    with open(os.path.join(ziel, "messwerte.csv"), "w", newline="", encoding="utf-8") as f:
        cur = dst.execute("SELECT * FROM messwerte ORDER BY zeit_utc, id")
        schreiber = csv.writer(f)
        schreiber.writerow([spalte[0] for spalte in cur.description])
        schreiber.writerows(cur)

    dst.close()
    src.close()
    os.replace(tmp, kopie_pfad)


if __name__ == "__main__":
    exportieren()
    print("Export fertig:", ZIEL)
