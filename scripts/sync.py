"""Install this skill into both personal discovery roots."""
import argparse,runpy,shutil,sys,tempfile
from pathlib import Path
from datetime import datetime
src=Path(__file__).resolve().parents[1]
args=argparse.ArgumentParser(description=__doc__)
args.add_argument('--check',action='store_true',help='Compare without writing any files')
verify=args.parse_args().check
skip=shutil.ignore_patterns('__pycache__','*.pyc','.DS_Store','._*','__MACOSX','Thumbs.db')
def inventory(folder):
    return {f.relative_to(folder):f.stat().st_size for f in folder.rglob('*') if f.is_file() and not skip('',f.relative_to(folder).parts)}
def same(a,b):
    if not b.is_dir() or inventory(a)!=inventory(b):return False
    return all((a/k).read_bytes()==(b/k).read_bytes() for k in inventory(a))
test=runpy.run_path(str(src/'scripts/validate.py'))['check']
test(src)
for platform in ('.claude','.agents'):
    dst=Path.home()/platform/'skills'/src.name
    if dst.is_symlink() or getattr(dst,'is_junction',lambda:False)():raise RuntimeError('Inspect linked installation '+str(dst))
    if not same(src,dst):
        if verify:raise RuntimeError('Installation differs '+str(dst))
        dst.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dst.parent.parent) as temp:
            stage=Path(temp)/src.name
            shutil.copytree(src,stage,ignore=skip)
            test(stage)
            if not same(src,stage):raise RuntimeError('Staged copy differs')
            backup=None
            if dst.exists():
                backup=dst.parent.parent/'skill-backups'/(src.name+'-'+datetime.now().strftime('%Y%m%d-%H%M%S-%f'))
                backup.parent.mkdir(exist_ok=True)
                dst.rename(backup);print('Previous version saved in',backup)
            try:stage.rename(dst)
            except Exception:
                if backup:backup.rename(dst)
                raise
    test(dst)
    if not same(src,dst):raise RuntimeError('Copy differs '+str(dst))
    print('Identical files',len(inventory(src)),dst)
