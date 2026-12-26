# my-PV AC THOR 9s

Reads the status of a my-PV AC THOR 9s heating rod controller from its local `data.jsn`, over HTTP without sign-in.
Read only: the profile sends no commands.

## Instance

- **Base URL:** `http://<address of the device>`, without a path. The profile adds `/data.jsn` itself; a base URL
  ending in `/data.jsn` asks for `/data.jsn/data.jsn` and gets HTTP 404.
- No credentials.

## Objects

| Object | Field | Note |
|---|---|---|
| Power, total / from PV / from the grid | `power_ac9`, `power_solar_ac9`, `power_grid_ac9` | W |
| Water temperature | `temp1` | the device sends 0.1 °C, the object divides by 10 |
| Power stage temperature | `temp_ps` | 0.1 °C, divided by 10 |
| Mains voltage | `volt_mains` | V |
| Mains frequency | `freq` | the device sends mHz, the object divides by 1000 |
| Boost, control state, error state | `boostactive`, `ctrlstate`, `error_state` | |

All capabilities read the same `data.jsn`; OBS sends one request for all of them.

## Notes

- The device accepts only about two connections at the same time. OBS sends one request at a time per instance, so
  this is no problem; a second client polling the device at the same time can still be refused.
- No HTTPS: the device answers on port 80 only.
