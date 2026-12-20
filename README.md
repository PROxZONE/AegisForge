# AegisForge source package

This repository contains the verified AegisForge 1.0.0 publication archive and a one-command assembler.

## Materialize the complete source

```bash
python3 assemble.py
```

The assembler will:

1. Clone the upstream Claude-BugHunter `v2.1.1` foundation.
2. Verify all eight archive chunks against SHA-256 `11f437e2020c8a544e6254db6b13ddda8beaeb069ab585baacac71253b958d27`.
3. Extract the 67 new or changed AegisForge files safely into the repository.
4. Leave the complete source tree ready for use.

Then run:

```bash
python3 -m aegisforge demo
make test
make lint
```

The validated release contains 91 skills, eight deterministic checks, universal AI-agent/MCP integration, a loopback lab, four report formats, and 35 new tests. Before packaging, 35 new tests, 299 inherited core tests, and 454 engagement-engine tests passed. The wheel also built and installed successfully.

AegisForge is for authorized security testing only. It does not provide unrestricted intrusion, credential-abuse, persistence, evasion, or destructive capabilities.
