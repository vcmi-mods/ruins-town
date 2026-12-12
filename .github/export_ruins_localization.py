#!/usr/bin/env python3
"""Isolate mutually exclusive editions for localization export; never overwrite source."""
import json, os, shutil, subprocess, tempfile
from pathlib import Path
EDITIONS=('01ancestral','02guardians','03wildlands','04modern')
MOD='ruins-town'

def write(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def load(path):return json.loads(path.read_text(encoding='utf-8-sig'))

def main():
    if os.environ.get('GITHUB_ACTIONS')!='true' or not os.environ.get('RUNNER_TEMP'):raise RuntimeError('Disposable CI runner only')
    root=Path.cwd().resolve();home=Path.home();install=home/'.local/share/vcmi/Mods'/MOD
    if not install.is_symlink() or install.resolve()!=root:raise RuntimeError('Expected checkout installation symlink')
    old=os.readlink(install);settings=home/'.config/vcmi/modSettings.json';original=settings.read_bytes() if settings.is_file() else None
    exported=home/'.cache/vcmi/extracted/translationFull'/MOD;out=Path(os.environ['RUNNER_TEMP'])/'ruins-localization';out.mkdir(parents=True,exist_ok=True);summary={}
    for edition in EDITIONS:
        dest=out/edition;dest.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='ruins-loc-',dir=os.environ['RUNNER_TEMP']) as temp:
            stage=Path(temp);shutil.copy2(root/'mod.json',stage/'mod.json');shutil.copytree(root/'content',stage/'content');shutil.copytree(root/'mods'/edition,stage/'mods'/edition)
            # Keep only the selected edition's base content for evidence. Child
            # modules have separate authored localization and are not overwritten.
            child=stage/'mods'/edition/'mods'
            if child.exists():shutil.rmtree(child)
            m=load(stage/'mods'/edition/'mod.json');m.pop('conflicts',None);m.pop('softDepends',None);m['keepDisabled']=False;write(stage/'mods'/edition/'mod.json',m)
            if exported.is_symlink():raise RuntimeError('Refusing symlinked export directory')
            if exported.exists():shutil.rmtree(exported)
            install.unlink()
            try:
                install.symlink_to(stage,target_is_directory=True)
                write(settings,{'activePreset':'default','presets':{'default':{'mods':['vcmi','core',MOD],'settings':{MOD:{edition:True}}}}})
                with (dest/'export.log').open('wb') as log:
                    r=subprocess.run(['vcmiserver',f'--translate-mod={MOD}'],stdout=log,stderr=subprocess.STDOUT,check=False)
                if exported.is_dir():shutil.copytree(exported,dest/'export',dirs_exist_ok=True)
                if r.returncode:raise RuntimeError(f'{edition}: exporter exited {r.returncode}')
                keys=set()
                for p in (dest/'export').rglob('english.json'):keys.update(k for k in load(p) if not k.startswith('mod.'))
                scoped={k for k in keys if f'{MOD}.{edition}.' in k or k.startswith(f'{MOD}.{edition}.')}
                foreign={k for k in keys for e in EDITIONS if e!=edition and f'{MOD}.{e}.' in k}
                if not scoped or foreign:raise RuntimeError(f'{edition}: missing own/foreign keys {len(scoped)}/{len(foreign)}')
                comparison=[]
                for p in (root/'mods'/edition/'content'/'translation').rglob('*.json'):
                    own={k for k in load(p) if not k.startswith('mod.')};comparison.append({'file':p.relative_to(root).as_posix(),'count':len(own),'unmatched':sorted(own-keys)})
                summary[edition]={'export_keys':len(keys),'edition_keys':len(scoped),'unmatched':sum(len(x['unmatched']) for x in comparison)}
                write(dest/'comparison.json',comparison);write(out/'summary.json',summary)
            finally:
                if install.is_symlink():install.unlink()
                if not install.exists():install.symlink_to(old,target_is_directory=True)
                if original is not None:settings.write_bytes(original)
                else:settings.unlink(missing_ok=True)
    assert set(summary)==set(EDITIONS)
if __name__=='__main__':main()
