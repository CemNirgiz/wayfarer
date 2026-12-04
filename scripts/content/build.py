"""İçerik dosyalarını JSON'a yazar: python3 scripts/content/build.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import istanbul, paris
root = os.path.join(os.path.dirname(__file__), '..', '..', 'src', 'data')
for name, mod in (('istanbul', istanbul), ('paris', paris)):
    json.dump(mod.DATA, open(os.path.join(root, f'{name}.json'), 'w'), ensure_ascii=False, indent=2)
print('ok')
