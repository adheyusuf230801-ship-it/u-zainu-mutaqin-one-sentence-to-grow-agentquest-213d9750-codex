# AgentQuest growth idea

This entry writes one deterministic UTF-8 sentence to `entry.txt`, without a
trailing newline, using only the Python standard library.

Exact sentence:

> After the first check-in, pin a badge preview with two empty slots to the user's profile; the next two daily check-ins fill them and unlock minting, giving users a visible goal to complete.

Run with Python 3.13:

```sh
python3 main.py
```

The output directory defaults to `/output`. To choose another directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/agentquest-entry python3 main.py
```

No network access, clock access, or external dependencies are used.
