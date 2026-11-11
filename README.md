# maivn-studio 2.3.1

This artifact-only release contains the verified Studio backend and frontend bundle. Source identities and the artifact digest are recorded in `release-manifest.json`.

Install with `python -m pip install maivn-studio==2.3.1`, then run `maivn studio`. Requires maivn 2.7.0 or later and Python 3.10 or later.

The publishing workflow verifies the artifact digest and metadata, checks the exact release tag and PyPI version, and tests installation on Python 3.10 and 3.12 before trusted publication.
