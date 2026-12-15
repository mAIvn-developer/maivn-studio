# mAIvn Studio 2.7.0

Install Studio with Python 3.11 or later.

```bash
python -m pip install maivn-studio==2.7.0
maivn studio
```

This release requires the mAIvn SDK from 3.3.0 up to, but excluding, 4.0. The wheel contains the Studio backend and built frontend. See [the developer guides](https://developer.maivn.io/docs) for configuration and examples.

The release manifest records the source revisions, frontend fingerprint and wheel checksum. The publishing workflow checks the release tag, package metadata and wheel contents, then tests installation with Python 3.11 and 3.12.
