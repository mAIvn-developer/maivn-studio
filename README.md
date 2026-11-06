# maivn-studio 2.2.0

This tag follows the prebuilt-wheel release process used for 2.1.0. The wheel contains the verified Studio backend and frontend bundle. Source identities and the artifact digest are recorded in `release-manifest.json`.

Install with `python -m pip install maivn-studio==2.2.0`, then run `maivn studio` from that environment. Requires maivn 2.6.0 or later and Python 3.10 or later.

The publishing workflow verifies the artifact digest and metadata, checks the exact release tag and PyPI version, and tests installation on Python 3.10 and 3.12 before trusted publication.
