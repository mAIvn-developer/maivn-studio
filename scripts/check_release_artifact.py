from __future__ import annotations
import hashlib
import json
from email.parser import BytesParser
from pathlib import Path
import zipfile

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / 'release-manifest.json').read_text())
wheels = list((root / 'dist').glob('*.whl'))
assert len(wheels) == 1
wheel = wheels[0]
assert wheel.name == manifest['wheel']
assert hashlib.sha256(wheel.read_bytes()).hexdigest() == manifest['sha256']
with zipfile.ZipFile(wheel) as archive:
    metadata_name, = [n for n in archive.namelist() if n.endswith('.dist-info/METADATA')]
    metadata = BytesParser().parsebytes(archive.read(metadata_name))
    assert metadata['Name'] == manifest['name']
    assert metadata['Version'] == manifest['version']
    assert metadata['Requires-Python'] == '>=3.11'
    assert 'maivn<4,>=3.3.0' in metadata.get_all('Requires-Dist', [])
    fingerprint = archive.read('maivn_studio/static.fingerprint').decode().strip()
    assert fingerprint == manifest['frontend_fingerprint']
    sources = [path for path in archive.namelist() if path.startswith('maivn_studio/')]
    assert len(sources) == manifest['packaged_source_files_verified']
    for filename in ('__main__.py', 'static/index.html', 'static/THIRD_PARTY_NOTICES'):
        assert archive.read('maivn_studio/' + filename)
print(json.dumps({'artifact': wheel.name, 'sha256': manifest['sha256'], 'status': 'PASS'}))
