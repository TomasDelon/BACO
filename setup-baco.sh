#!/bin/sh
set -eu
BACO_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$BACO_ROOT"
BACO_PYTHON=${BACO_PYTHON:-python3}
"$BACO_PYTHON" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else "BACO requiert Python 3.11 ou plus récent.")'
if [ ! -x .venv/bin/python ]; then
    "$BACO_PYTHON" -m venv .venv
fi
# Locked local wheels cover CPython 3.11 through 3.14 on Linux x86_64.
# No network is needed or attempted during installation or study.
.venv/bin/python -m pip install --no-index --find-links wheelhouse --require-hashes -r requirements.lock
.venv/bin/python -c 'from importlib.metadata import version; assert version("Flask")=="3.1.3"; assert version("fsrs")=="6.3.3"; print("Dépendances BACO vérifiées.")'
