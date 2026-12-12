import re, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; MOD=ROOT/'mod/RoadsAndReserves'
def tokens(text): return re.findall(r'"(?:[^"\\]|\\.)*"|#[^\n]*|[{}]|[^\s{}]+',text)
class ScriptTests(unittest.TestCase):
    def setUp(self):
        self.events=(MOD/'events/rr_events.txt').read_text(encoding='utf-8-sig'); self.decision=(MOD/'common/decisions/rr_decisions.txt').read_text(encoding='utf-8-sig'); self.effects=(MOD/'common/scripted_effects/rr_effects.txt').read_text(encoding='utf-8-sig')
    def test_braces_and_strings(self):
        for path in MOD.rglob('*.txt'):
            depth=0
            for token in tokens(path.read_text(encoding='utf-8-sig')):
                if token.startswith('#'): continue
                if token=='{': depth+=1
                if token=='}': depth-=1
                self.assertGreaterEqual(depth,0,str(path))
            self.assertEqual(depth,0,str(path))
    def test_event_graph_has_no_missing_targets(self):
        ids=set(re.findall(r'^(rr_reserves\.\d+)\s*=\s*\{',self.events,re.M))
        self.assertEqual(len(ids),3)
        for key in re.findall(r'id\s*=\s*(rr_reserves\.\d+)',self.events+self.decision+self.effects): self.assertIn(key,ids)
    def test_localization_coverage_and_bom(self):
        locales=[]
        for language in ['english','spanish']:
            path=MOD/'localization'/language/f'rr_l_{language}.yml'; data=path.read_bytes(); self.assertTrue(data.startswith(b'\xef\xbb\xbf'))
            text=data.decode('utf-8-sig'); keys=re.findall(r'^\s+(rr_[\w.]+):0 ',text,re.M); self.assertEqual(len(keys),len(set(keys))); locales.append(set(keys))
        self.assertEqual(*locales)
        refs=set(re.findall(r'(?:title|desc|name|selection_tooltip|confirm_text|modifier)\s*=\s*(rr_[\w.]+)',self.events+self.decision+self.effects))
        refs.add('rr_inspect_supply_roads'); self.assertTrue(refs<=locales[0],refs-locales[0])
    def test_repeat_reward_guard_and_player_only(self):
        self.assertRegex(self.decision,r'cooldown\s*=\s*\{\s*years\s*=\s*5')
        self.assertIn('is_ai = no',self.decision); self.assertIn('ai_potential = { always = no }',self.decision)
        self.assertEqual(self.effects.count('remove_short_term_gold ='),2); self.assertNotIn('add_gold',self.events+self.effects)
        self.assertIn('gold >= 40',self.events); self.assertIn('gold >= 25',self.events)
    def test_modifiers_are_temporary(self):
        self.assertEqual(self.effects.count('years = 3'),2); self.assertEqual(self.effects.count('years = 2'),1)
        modifiers=(MOD/'common/modifiers/rr_modifiers.txt').read_text(encoding='utf-8-sig')
        self.assertIn('all_tax_mult = 0.05',modifiers); self.assertIn('popular_opinion_add = 10',modifiers)
    def test_no_vanilla_replacements(self):
        descriptor=(MOD/'descriptor.mod').read_text()
        self.assertNotIn('replace_path',descriptor); self.assertIn('supported_version="1.21.*"',descriptor)
        self.assertTrue(all(p.name.startswith('rr_') for p in MOD.rglob('*.txt')))
