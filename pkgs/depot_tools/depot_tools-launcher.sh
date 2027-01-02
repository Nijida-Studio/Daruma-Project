#!/bin/sh
# Daruma: RPM owns the fixed checkout tools and interpreter; no implicit bootstrap.
set -eu
app=/opt/daruma.opt/depot_tools
export PATH="/opt/daruma.opt/python/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$app"
export DEPOT_TOOLS_UPDATE=0 DEPOT_TOOLS_METRICS=0 DEPOT_TOOLS_COLLECT_METRICS=0
export VPYTHON_BYPASS='manually managed python not supported by chrome operations'
export PYTHONDONTWRITEBYTECODE=1
export DARUMA_DEPOT_TOOLS_NO_BOOTSTRAP=1
unset PYTHONHOME PYTHONPATH
case "${0##*/}" in
  gclient) exec /opt/daruma.opt/python/bin/python3 "$app/gclient.py" "$@" ;;
  fetch) exec /opt/daruma.opt/python/bin/python3 "$app/fetch.py" "$@" ;;
  *) printf '%s\n' 'Unsupported depot_tools public entry point' >&2; exit 2 ;;
esac
