# mAIvn Studio

Run your mAIvn agents on your own computer and see what each step did.

![mAIvn Studio showing a finished support run](https://raw.githubusercontent.com/mAIvn-developer/mAIvn-developer/main/assets/studio-run.jpg)

## Install and open

```bash
pip install maivn-studio
maivn studio
```

You need Python 3.11 or newer, mAIvn SDK 3.3 or newer, and an API key from the [Developer Portal](https://developer.maivn.io/signup).

## What you can do

- Find the agents in your project and talk to them.
- Watch tool calls, approvals and answers arrive as they happen.
- Answer an approval in the conversation.
- Open an earlier run and read it step by step.
- Change the model tier, planning and output settings before a run.

Start with the [Studio guide](https://developer.maivn.io/docs/studio/getting-started), then [authoring and debugging](https://developer.maivn.io/docs/studio/authoring-debugging). To try it with ready-made agents, use [maivn-demos](https://github.com/mAIvn-developer/maivn-demos).

## About this repository

Each release tag holds the built package that is on [PyPI](https://pypi.org/project/maivn-studio/), with its manifest and checksum. Report problems in [Issues](https://github.com/mAIvn-developer/maivn-studio/issues), without API keys or customer data.

Studio uses the Business Source License 1.1. You can use it in production, but you can't offer it to others as a commercial hosted developer-tool service. Each version changes to Apache 2.0 under the terms in [LICENSE](LICENSE).
