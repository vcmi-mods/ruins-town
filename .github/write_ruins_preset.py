#!/usr/bin/env python3
"""One independent Ruins edition per VCMI startup check."""
import argparse
import json
from pathlib import Path
from mod_metadata_common import find_mods, load_jsonc, mod_json_path
EDITIONS = ('01ancestral','02guardians','03wildlands','04modern')

def build_preset(root, mod_id, edition, mode):
    settings = {}; manifests = {}; external = {}
    for directory, segments in find_mods(root):
        if not segments: continue
        key = '.'.join(segments).lower(); m = load_jsonc(mod_json_path(directory)); manifests[key] = m
        settings[key] = key == edition or (key == '05bonusicons' and mode == 'icons')
    assert edition in settings and sum(bool(settings.get(x)) for x in EDITIONS) == 1
    for key, m in manifests.items():
        if not key.startswith(edition+'.'): continue
        child = key.rsplit('.',1)[-1]
        if (mode == 'icons' and child == 'bonusicons') or (mode == 'legacy' and child == 'legacy') or (mode == 'hota' and any(d.startswith('hota.') for d in m.get('depends',[]))):
            settings[key] = True
            for dep in m.get('depends',[]):
                owner, _, sub = dep.lower().partition('.')
                if owner in (mod_id,'core','vcmi'): continue
                external.setdefault(owner,{})
                if sub:
                    parts=sub.split('.')
                    for i in range(1,len(parts)+1): external[owner]['.'.join(parts[:i])] = True
    if mode=='hota': assert 'hota' in external, 'No HotA connector selected'
    if mode=='icons': assert settings.get(edition+'.bonusicons'), 'No icon connector selected'
    if mode=='legacy': assert settings.get(edition+'.legacy'), 'No Legacy View selected'
    return {'activePreset':'default','presets':{'default':{'mods':['vcmi','core',mod_id]+sorted(external),'settings':{mod_id:settings,**external}}}}

def main():
    p=argparse.ArgumentParser();p.add_argument('mod_id');p.add_argument('edition',choices=EDITIONS);p.add_argument('mode',choices=('base','icons','legacy','hota'));a=p.parse_args()
    path=Path.home()/'.config/vcmi/modSettings.json';path.parent.mkdir(parents=True,exist_ok=True)
    preset=build_preset(Path.cwd(),a.mod_id,a.edition,a.mode);path.write_text(json.dumps(preset,indent=2)+'\n',encoding='utf-8');print(json.dumps(preset,indent=2))
if __name__=='__main__':main()
