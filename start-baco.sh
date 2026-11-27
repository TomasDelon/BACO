#!/bin/sh
set -eu
BACO_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$BACO_ROOT"
if [ ! -x .venv/bin/python ]; then
    ./setup-baco.sh
fi
exec .venv/bin/python -m server.cli serve "$@"
