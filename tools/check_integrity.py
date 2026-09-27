"""Check the published archive manifest without CUDA or third-party packages."""
from pathlib import Path
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1]
manifest=json.loads((ROOT/'SHA256SUMS.json').read_text(encoding='utf-8'))
bad=[]
for name,expected in manifest['files'].items():
    p=ROOT/name
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=expected:bad.append(name)
print(json.dumps(dict(passed=not bad,checked=len(manifest['files']),mismatches=bad),indent=2))
sys.exit(bool(bad))
