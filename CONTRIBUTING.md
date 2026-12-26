# Contributing a profile

> 🇩🇪 [Deutsche Version](CONTRIBUTING.de.md)

Thank you for sharing a profile. A good profile works for others without them having to read its JSON.

## What a contribution contains

One folder `profiles/<manufacturer>/<device>/` with three files:

| File | Content |
|---|---|
| `profile.json` | Exported with **Export profile** in OBS. It must name an `author` and a `version`. |
| `fixtures.json` | Exported with **Export test data** in OBS. Every object of the profile needs an answer in it. |
| `README.md` | The device, the firmware you tested with, the API it uses and anything others should know. |

Leave `index.json` alone: CI writes it after the merge.

## Privacy

`fixtures.json` contains real answers of your device. OBS trims them to the values the profile reads, so serial numbers,
IP addresses or network names are removed, and it refuses to export a secret or the base URL of the instance. Still,
look at the file before you submit it: the remaining values are readings of your device.

A profile never contains credentials or hosts. Credentials are instance fields marked `secret`; OBS refuses to export a
profile that holds the value of one.

## Checking locally

In a checkout of open bridge server:

```bash
python -m obs.adapters.http_api.check /path/to/profile.json --fixtures /path/to/fixtures.json
```

The exit code is not 0 if anything fails; the output names the failing object or answer.

## Updating a profile

Raise `version` with every change. OBS shows instances that use the profile that an update exists, and the update goes
through the usual preview: new objects are offered, removed capabilities must be confirmed. Keep capability ids stable,
because bindings refer to them.

## Review

The team checks that the profile does what its README says, that its requests only read unless it says otherwise, and
that the test data hold nothing private. CI must be green.
