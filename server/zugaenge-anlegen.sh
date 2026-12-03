#!/usr/bin/env bash
# Creates the MQTT accounts: ingest, lehrkraft, and one per line in teams.txt
# (Team-Kürzel, e.g. 265a-team-03). Run again whenever teams.txt changes:
# existing passwords are kept, new teams get one.
# Output: zugangsdaten.csv (team,passwort) -- never commit it.
set -euo pipefail
cd "$(dirname "$0")"

[ -f teams.txt ] || { echo "teams.txt fehlt (eine Zeile pro Team-Kürzel)"; exit 1; }
mkdir -p secrets data export
touch zugangsdaten.csv

neues_passwort() { openssl rand -base64 12 | tr -d '/+=' | cut -c1-12; }

passwort_fuer() {   # keep an existing password, otherwise create one
  local name="$1" pw
  pw=$(awk -F, -v n="$name" '$1==n {print $2}' zugangsdaten.csv)
  if [ -z "$pw" ]; then pw=$(neues_passwort); echo "$name,$pw" >> zugangsdaten.csv; fi
  echo "$pw"
}

# ingest password goes to the file the ingest container reads
passwort_fuer ingest > secrets/ingest_password

namen=(ingest lehrkraft)
while read -r team; do
  team="${team%%#*}"; team="$(echo "$team" | tr -d '[:space:]')"
  [ -n "$team" ] && namen+=("$team")
done < teams.txt

# Build the plain password file, then hash it inside the mosquitto container.
plain=$(mktemp)
for n in "${namen[@]}"; do echo "$n:$(passwort_fuer "$n")" >> "$plain"; done

docker compose run --rm -T --entrypoint sh mosquitto -c '
  cat > /mosquitto/secrets/passwd &&
  mosquitto_passwd -U /mosquitto/secrets/passwd &&
  chown mosquitto:mosquitto /mosquitto/secrets/passwd &&
  chmod 0600 /mosquitto/secrets/passwd' < "$plain"
rm -f "$plain"
chmod 600 zugangsdaten.csv secrets/ingest_password

docker compose kill -s HUP mosquitto 2>/dev/null || true   # reload accounts if running
echo "Fertig: ${#namen[@]} Zugänge. Passwörter in zugangsdaten.csv"
