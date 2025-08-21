#!/bin/bash
set -euo pipefail
exec > >(tee >(redo-stamp))

redo-ifchange .hourly.txt

show gcloud organizations list --format='value(name)' |
  sed 's#^#organizations/#' \
;
