"""Explicit opt-in fixture, only in this checkout's separate TestProfile.
This test-only mod is NOT included in the release. It grants test funds and
executes all three production effects once in the disposable starting campaign.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]; profile=ROOT/'TestProfile'
if not (profile/'dlc_load.json').exists(): raise SystemExit('Run prepare_test.py first.')
fixture=profile/'mod/RRFixture'; (fixture/'common/on_action').mkdir(parents=True,exist_ok=True)
(fixture/'descriptor.mod').write_text('name="Roads and Reserves TEST FIXTURE"\nsupported_version="1.21.*"\n',encoding='utf-8-sig')
(profile/'mod/RRFixture.mod').write_text((fixture/'descriptor.mod').read_text(encoding='utf-8-sig')+'path="'+fixture.as_posix()+'"\n',encoding='utf-8-sig')
script='''on_game_start_after_lobby = { on_actions = { rr_test_boot } }
rr_test_boot = {
 effect = {
  every_player = {
   debug_log = "RR_TEST BEGIN native production-effects fixture"
   add_gold = 1000
   set_variable = { name = rr_test_expected value = gold }
   change_variable = { name = rr_test_expected subtract = 40 }
   rr_repair_roads_effect = yes
   if = { limit = { gold = var:rr_test_expected } debug_log = "RR_TEST PASS road costs 40 gold" }
   else = { debug_log = "RR_TEST FAIL road gold" }
   if = { limit = { capital_county = { has_county_modifier = rr_repaired_roads } } debug_log = "RR_TEST PASS road county modifier" }
   else = { debug_log = "RR_TEST FAIL road modifier" }
   change_variable = { name = rr_test_expected subtract = 25 }
   rr_stock_granaries_effect = yes
   if = { limit = { gold = var:rr_test_expected } debug_log = "RR_TEST PASS granary costs 25 gold" }
   else = { debug_log = "RR_TEST FAIL granary gold" }
   if = { limit = { capital_county = { has_county_modifier = rr_stocked_granaries } } debug_log = "RR_TEST PASS granary county modifier" }
   else = { debug_log = "RR_TEST FAIL granary modifier" }
   rr_review_accounts_effect = yes
   if = { limit = { has_character_modifier = rr_recorded_accounts } debug_log = "RR_TEST PASS accounts character modifier" }
   else = { debug_log = "RR_TEST FAIL accounts modifier" }
   remove_variable = rr_test_expected
   debug_log = "RR_TEST END"
   trigger_event = { id = rr_reserves.0001 }
  }
 }
}
'''
(fixture/'common/on_action/rr_test.txt').write_text(script,encoding='utf-8-sig')
config=json.loads((profile/'dlc_load.json').read_text()); config['enabled_mods']=['mod/RoadsAndReserves.mod','mod/RRFixture.mod']
(profile/'dlc_load.json').write_text(json.dumps(config))
print('Enabled isolated fixture. It is not part of the distributable mod.')
