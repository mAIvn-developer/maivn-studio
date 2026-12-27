from __future__ import annotations
import importlib.metadata
import importlib.resources
import json
from pathlib import Path
from maivn import Client
from maivn_studio import __version__

assert __version__ == json.loads((Path(__file__).resolve().parents[1] / 'release-manifest.json').read_text(encoding='utf-8'))['version']
assert callable(Client.review_redaction)
assert callable(Client.approve_redaction)
assert callable(Client.adjust_documents)
package = importlib.resources.files('maivn_studio')
for filename in ('static/index.html', 'static/THIRD_PARTY_NOTICES'):
    assert package.joinpath(filename).read_bytes()
print(json.dumps({name: importlib.metadata.version(name) for name in ('maivn-studio', 'maivn', 'maivn-contracts')}))
