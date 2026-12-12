# Roads and Reserves

A small **Crusader Kings III 1.21** event mod about the unglamorous work of keeping a capital supplied. A player-only decision opens a choice between repairing roads, stocking granaries, or reviewing the accounts personally. It adds new keys instead of overwriting vanilla decisions.

## The choices

| Choice | Cost | Effect |
| --- | --- | --- |
| Repair the road | 40 gold | Capital county: +5% county tax and +5 popular opinion for 3 years |
| Fill the granary | 25 gold | Capital county: +10 popular opinion for 3 years |
| Review the accounts | 10 stress | +5% monthly stewardship lifestyle experience for 2 years |
| Leave it for now | Nothing | No benefit; the decision's cooldown still applies |

The decision requires a landed adult player ruler, peace, freedom from imprisonment, and a capital county. It has a five-year cooldown. The paid choices have 30-day narrative follow-ups without a second reward. AI rulers cannot select the decision.

## Install

Extract the release's `RoadsAndReserves` folder **and** `RoadsAndReserves.mod` into `Documents/Paradox Interactive/Crusader Kings III/mod`. Add the local mod to a playset in the launcher. Start a disposable campaign first, then look for **Inspect the Supply Roads** in Decisions. Do not install over another mod directory.

English and Spanish localization are included. No DLC is declared as a dependency. Keep a backup before altering a real campaign's mod list.

## Development

Run `python -m unittest discover -s tests`. The tests inspect the actual script graph, namespaced keys, cooldown and localization contracts; they do not replace game-engine testing. See [validation](docs/validation.md) for the exact coverage.

Balance is intentionally modest and is not calibrated by long campaign playtests. This is an original, AI-assisted portfolio project, not an official Paradox or Alderon product. Code and original text are MIT licensed. The decision references an installed vanilla illustration; no game asset is redistributed.
