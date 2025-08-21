#!/bin/bash
set -euo pipefail
redo-ifchange organizations.list projects.list folders.list

cat organizations.list projects.list folders.list |
  sed 's#$#/all#' |
  xargs -r redo-ifchange
