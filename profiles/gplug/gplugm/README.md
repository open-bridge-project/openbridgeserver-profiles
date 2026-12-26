# gPlugM (Tasmota, SML)

Reads a smart meter through a gPlugM, an ESP32 adapter for the meter's customer interface that runs Tasmota with an
SML script. Tasmota answers the command `Status 10` over `/cm` with the values of the script, over HTTP without
sign-in. Read only: the profile sends no other command.

Tested with Tasmota 14.5.0 on a gPlugM at a Landis+Gyr E450.

## Instance

- **Base URL:** `http://<address of the gPlugM>`, without a path. The profile asks for `/cm?cmnd=Status 10` itself.
- **Meter prefix** (optional, default `z`): the key of the meter below `StatusSNS` in the answer. Open
  `http://<address>/cm?cmnd=Status%2010` in a browser to see it.
- No credentials. If a web password is set in Tasmota, the profile cannot sign in.

## Objects

| Object | Field | OBIS | Unit |
|---|---|---|---|
| Active power import / export | `Pi`, `Po` | 1.7.0, 2.7.0 | W |
| Current L1, L2, L3 | `I1`, `I2`, `I3` | | A |
| Meter import / export | `Ei`, `Eo` | 1.8.0, 2.8.0 | kWh |
| Meter import tariff 1 / 2 | `Ei1`, `Ei2` | 1.8.1, 1.8.2 | kWh |
| Meter export tariff 1 / 2 | `Eo1`, `Eo2` | 2.8.1, 2.8.2 | kWh |

The field names come from the SML script on the device. A script with other names needs the value paths of the
profile adjusted. The script tested also sends reactive energy (`Q5` to `Q8`); the profile leaves it out.

All capabilities read the same answer; OBS sends one request for all of them.

## Notes

- The script tested reads power every 5 seconds and the meter readings once a minute, so the meter objects poll every
  5 minutes.
- The answer also holds the meter's serial number (`SMid`). The profile does not read it, and the test data leave it out.
