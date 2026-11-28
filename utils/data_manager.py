import json
from pathlib import Path
import warnings
ROOT=Path(__file__).resolve().parents[1]
class DataManager:
    def __init__(self, root=ROOT): self.root=Path(root)
    def load(self, name, default):
        path=self.root/name
        try:
            value=json.loads(path.read_text(encoding='utf-8'))
            if not isinstance(value,type(default)): raise ValueError('Unexpected data type')
            return value
        except FileNotFoundError: return default
        except (ValueError,OSError) as e:
            warnings.warn(f'Cannot read {path}: {e}; using empty/default data')
            return default
    def save(self,name,value):
        path=self.root/name
        path.parent.mkdir(parents=True,exist_ok=True)
        temp=path.with_suffix('.tmp')
        temp.write_text(json.dumps(value,indent=2,default=str),encoding='utf-8')
        temp.replace(path)
    def append(self,name,value):
        records=self.load(name,[]); records.append(value); self.save(name,records)
