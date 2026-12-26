## Profile

- Device and firmware:
- What it reads or does:

## Checks

- [ ] `profiles/<manufacturer>/<device>/` has `profile.json`, `fixtures.json` and `README.md`
- [ ] `version` raised (for an update)
- [ ] `python -m obs.adapters.http_api.check profile.json --fixtures fixtures.json` passes
- [ ] I looked at `fixtures.json`; it holds nothing I would not publish
- [ ] `index.json` is not part of this pull request
