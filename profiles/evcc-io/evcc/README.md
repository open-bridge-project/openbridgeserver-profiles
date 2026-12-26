# evcc

Reads energy flow, battery, tariffs and charge points from the local REST API of an [evcc](https://evcc.io) instance,
over HTTP without sign-in. Useful when evcc is not connected to OBS through Home Assistant or MQTT.
Read only: evcc asks for an admin sign-in before it accepts a change, and the profile sends no commands.

Tested with evcc 0.321.1.

## Instance

- **Base URL:** `http://<address of evcc>:7070`, without a path. The profile adds `/api/state` itself.
- No credentials.

## Objects

| Object | Field in `/api/state` | Note |
|---|---|---|
| Grid power | `grid.power` | W, positive = import, negative = export |
| Grid meter import / export | `grid.energy`, `grid.returnEnergy` | kWh |
| PV power, home power | `pvPower`, `homePower` | W |
| Battery power | `battery.power` | W, positive = discharge, negative = charge |
| Battery state of charge | `battery.soc` | % |
| Grid tariff, feed-in tariff | `tariffGrid`, `tariffFeedIn` | in the currency evcc is set to, per kWh |
| Charge power | `loadpoints.N.chargePower` | W |
| Charging, vehicle connected | `loadpoints.N.charging`, `loadpoints.N.connected` | boolean |
| Charge mode | `loadpoints.N.mode` | the raw evcc value, e.g. `off`, `now`, `minpv`, `pv` |
| Session energy | `loadpoints.N.sessionEnergy` | evcc sends Wh, the object divides by 1000 |
| Vehicle state of charge, vehicle | `loadpoints.N.vehicleSoc`, `loadpoints.N.vehicleTitle` | empty while no vehicle is connected |

The charge point objects take the parameter **loadpoint**, the index of the charge point in evcc: `0` is the first.
For a second charge point, add the objects again with `1`.

All capabilities read the same `/api/state`; OBS sends one request for all of them.

## Notes

- Without a battery in evcc, `battery.power` and `battery.soc` are missing; delete those objects.
- `/api/state` is about 60 KB, since it also carries forecasts and statistics. The profile reads only the fields above.
