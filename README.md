# open bridge server profiles

> 🇩🇪 [Deutsche Version](README.de.md)

Profiles for the **HTTP API** adapter of [open bridge server](https://github.com/open-bridge-project/openbridgeserver) (OBS),
written by users for users. A profile describes an HTTP API declaratively: which requests exist, where a value sits in the
answer and which datapoints OBS proposes. It holds no code, no hosts and no credentials; those belong to the OBS instance.

The OBS team keeps this repository and reviews contributions. It does not write or maintain the profiles itself: whoever
owns a device knows it best.

## Use a profile

In OBS, choose **From catalog** in one of two places, as an admin:

- **When you create or edit an HTTP API instance** under **Adapters**, next to **Load file**. **Preview** puts the profile
  into the form, and OBS checks the catalog entry again when you save.
- **In Profile & objects** of an existing instance. **Preview** shows what changes before anything does; this is the way
  to update a profile.

OBS reads [`index.json`](index.json) of this repository and checks the SHA-256 of the profile you pick. You can also
download a `profile.json` from here and use **Load file** or **Import profile**.

## Share a profile

There are three ways, pick the one that suits you:

1. **Hand on the file.** Export it in OBS with **Export profile** and pass it on.
2. **Submit it here without Git.** Open an issue with the form
   [Submit a profile](../../issues/new?template=profile.yml) and attach the profile and its test data. The team turns it
   into a pull request.
3. **Open a pull request yourself**, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Layout

```
profiles/<manufacturer>/<device>/
    profile.json      # the profile as OBS exports it
    fixtures.json     # recorded answers of the device, as OBS exports them ("Export test data")
    README.md         # device, tested firmware, notes
index.json            # written by CI on main, never by hand
tools/build_index.py  # builds index.json
```

Folder names are lower case letters, digits, `.`, `_` or `-`. The id of a profile in the catalog is
`<manufacturer>/<device>`, e.g. `my-pv/ac-thor-9s`.

## Checks

CI checks every profile with OBS itself, not with a copy of its schema:

```bash
python -m obs.adapters.http_api.check profiles/<manufacturer>/<device>/profile.json \
  --fixtures profiles/<manufacturer>/<device>/fixtures.json
```

This validates the profile exactly as the OBS import does and evaluates every object against the recorded answers: each
one must find its value. Run it in an OBS checkout before you submit.

## Licence

[MIT](LICENSE), like open bridge server. By contributing a profile you agree to share it under this licence.
