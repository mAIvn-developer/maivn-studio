from __future__ import annotations
import importlib.metadata
import importlib.resources
import json
from maivn import Client
from maivn_studio import __version__

assert __version__ == '2.2.0'
assert callable(Client.review_redaction)
assert callable(Client.approve_redaction)
package = importlib.resources.files('maivn_studio')
for filename in ('static/index.html', 'static/THIRD_PARTY_NOTICES'):
    assert package.joinpath(filename).read_bytes()
print(json.dumps({name: importlib.metadata.version(name) for name in ('maivn-studio', 'maivn', 'maivn-contracts')}))
