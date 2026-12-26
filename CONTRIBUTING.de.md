# Ein Profil beitragen

> 🇬🇧 [English version](CONTRIBUTING.md)

Danke, dass du ein Profil teilst. Ein gutes Profil funktioniert für andere, ohne dass sie sein JSON lesen müssen.

## Was ein Beitrag enthält

Einen Ordner `profiles/<hersteller>/<gerät>/` mit drei Dateien:

| Datei | Inhalt |
|---|---|
| `profile.json` | In OBS mit **Profil exportieren** exportiert. Es muss einen `author` und eine `version` nennen. |
| `fixtures.json` | In OBS mit **Testdaten exportieren** exportiert. Jedes Objekt des Profils braucht darin eine Antwort. |
| `README.md` | Das Gerät, die getestete Firmware, die verwendete API und alles, was andere wissen sollten. |

Die `index.json` nicht anfassen: Die schreibt die CI nach dem Merge.

## Datenschutz

Die `fixtures.json` enthält echte Antworten deines Geräts. OBS kürzt sie auf die Werte, die das Profil liest, so dass
Seriennummern, IP-Adressen oder Netzwerknamen entfernt sind, und verweigert den Export eines Geheimnisses oder der
Basis-URL der Instanz. Sieh dir die Datei trotzdem vor dem Einreichen an: Die übrigen Werte sind Messwerte deines Geräts.

Ein Profil enthält nie Zugangsdaten oder Hosts. Zugangsdaten sind Instanzfelder mit `secret`; OBS verweigert den Export
eines Profils, das den Wert eines solchen Felds enthält.

## Lokal prüfen

In einem Checkout von open bridge server:

```bash
python -m obs.adapters.http_api.check /pfad/zu/profile.json --fixtures /pfad/zu/fixtures.json
```

Schlägt etwas fehl, ist der Exit-Code nicht 0; die Ausgabe nennt das betroffene Objekt oder die Antwort.

## Ein Profil aktualisieren

Erhöhe `version` bei jeder Änderung. OBS zeigt Instanzen, die das Profil verwenden, dass ein Update existiert, und das
Update läuft durch die übliche Vorschau: Neue Objekte werden angeboten, entfernte Fähigkeiten müssen bestätigt werden.
Halte die Ids der Fähigkeiten stabil, denn Bindings verweisen darauf.

## Review

Das Team prüft, dass das Profil tut, was sein README sagt, dass seine Anfragen nur lesen, sofern es nichts anderes sagt,
und dass die Testdaten nichts Privates enthalten. Die CI muss grün sein.
