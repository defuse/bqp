#!/bin/bash
set -euo pipefail

cd -- "$(dirname -- "$0")"
exec pelican content --fatal warnings
