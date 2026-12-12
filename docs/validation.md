# Validation — 12 December 2026

The installed game reports **CK3 1.21.1.1 (Florin)**. Testing used a separate `-userdir` under this checkout, a new Scotland campaign and the opt-in test fixture. The normal profile, playsets and campaign saves were not edited. Installed expansions were available; a separate DLC-free run has not been performed.

## Checks performed

- Six portable tests cover script structure, event references, localization keys/BOM, player-only access, the five-year cooldown, explicit costs, temporary modifiers and additive file layout.
- Five native-engine assertions passed: road cost 40 gold; road county modifier; granary cost 25 gold; granary county modifier; accounts character modifier. See [the captured report](native-test-report.txt).
- The game error log was empty after the corrected scripts loaded. The native parser originally caught negative `add_gold` values and missing BOMs; those were fixed using `remove_short_term_gold` and UTF-8 BOM encoding.
- The actual Decisions menu showed **Inspect the Supply Roads**, its requirements and five-year cooldown. Taking it opened the event. Choosing the road reduced the displayed gold from 966 to 926. Taking the decision then choosing to leave it applied the cooldown.
- English event layout was visually inspected. Spanish has key parity but has not had an in-game visual pass.

![Actual event in the isolated CK3 campaign](images/event.png)

The screenshot is from a development campaign with test funds and modifiers supplied by the fixture. It shows the normal event UI and original text, not a normal campaign's starting balance.

## Repeat locally

Run `python scripts/prepare_test.py`, then `python scripts/prepare_fixture.py`. The second command explicitly enables a test-only mod under `TestProfile`; it creates test money and invokes the real production effects. It is excluded from release archives.

Launch the installed executable with:

```text
-userdir="C:\path\to\ck3-roads-and-reserves\TestProfile" -debug_mode -skip -play=k_scotland -suppress_error_log
```

Look for `RR_TEST PASS` and `RR_TEST END` in the profile's `logs/debug.log`, and check `logs/error.log` for mod errors. A new game invokes the fixture; loading an existing save does not. Normal users should install only the release mod, never the fixture.

## Remaining limits

The 30-day follow-up references were checked and scheduled by the native engine, but their delayed UI presentation has not been visually verified. Long campaign balance, multiplayer, save removal, Spanish layout and other game patches remain untested. CI validates scripts; it does not run the proprietary game.
