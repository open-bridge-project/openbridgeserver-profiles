# open bridge server Profile

> 🇬🇧 [English version](README.md)

Profile für den **HTTP-API**-Adapter von [open bridge server](https://github.com/open-bridge-project/openbridgeserver)
(OBS), von Anwendern für Anwender. Ein Profil beschreibt eine HTTP-API deklarativ: welche Anfragen es gibt, wo ein Wert
in der Antwort steht und welche Datenpunkte OBS vorschlägt. Es enthält keinen Code, keine Hosts und keine Zugangsdaten;
die gehören zur OBS-Instanz.

Das OBS-Team pflegt dieses Repository und prüft die Beiträge. Die Profile selbst schreibt und wartet es nicht: Wer ein
Gerät besitzt, kennt es am besten.

## Ein Profil verwenden

In OBS wählst du als Admin an einer von zwei Stellen **Aus Katalog**:

- **Beim Anlegen oder Bearbeiten einer HTTP-API-Instanz** unter **Adapter**, neben **Datei laden**. **Vorschau** setzt
  das Profil ins Formular, und beim Speichern prüft OBS den Katalogeintrag noch einmal.
- **In Profil & Objekte** einer bestehenden Instanz. **Vorschau** zeigt, was sich ändert, bevor sich etwas ändert; das
  ist der Weg, ein Profil zu aktualisieren.

OBS liest die [`index.json`](index.json) dieses Repositorys und prüft den SHA-256 des gewählten Profils. Du kannst auch
eine `profile.json` von hier herunterladen und mit **Datei laden** oder **Profil importieren** verwenden.

## Ein Profil teilen

Es gibt drei Wege, nimm den, der dir passt:

1. **Die Datei weitergeben.** In OBS mit **Profil exportieren** exportieren und weitergeben.
2. **Hier einreichen, ohne Git.** Ein Issue mit dem Formular [Submit a profile](../../issues/new?template=profile.yml)
   eröffnen und Profil und Testdaten anhängen. Das Team macht daraus einen Pull Request.
3. **Selbst einen Pull Request eröffnen**, siehe [CONTRIBUTING.de.md](CONTRIBUTING.de.md).

## Aufbau

```
profiles/<hersteller>/<gerät>/
    profile.json      # das Profil, wie OBS es exportiert
    fixtures.json     # aufgezeichnete Antworten des Geräts, wie OBS sie exportiert ("Testdaten exportieren")
    README.md         # Gerät, getestete Firmware, Hinweise
index.json            # schreibt die CI auf main, nie von Hand
tools/build_index.py  # baut die index.json
```

Ordnernamen bestehen aus Kleinbuchstaben, Ziffern, `.`, `_` oder `-`. Die Id eines Profils im Katalog ist
`<hersteller>/<gerät>`, z. B. `my-pv/ac-thor-9s`.

## Prüfungen

Die CI prüft jedes Profil mit OBS selbst, nicht mit einer Kopie seines Schemas:

```bash
python -m obs.adapters.http_api.check profiles/<hersteller>/<gerät>/profile.json \
  --fixtures profiles/<hersteller>/<gerät>/fixtures.json
```

Das validiert das Profil genau wie der Import in OBS und wertet jedes Objekt gegen die aufgezeichneten Antworten aus:
Jedes muss seinen Wert finden. Führe es vor dem Einreichen in einem OBS-Checkout aus.

## Lizenz

[MIT](LICENSE), wie open bridge server. Mit einem Beitrag stimmst du zu, dein Profil unter dieser Lizenz zu teilen.
