#!/bin/bash
set -euo pipefail

cd -- "$(dirname -- "$0")"
exec pelican content --fatal warnings -o ../www -e RELATIVE_URLS=false 'DISQUS_SITENAME="bqpio"'
