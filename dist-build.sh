#!/usr/bin/env bash
# Shortcut: delegates to wiki/scripts/dist_build.sh
exec "$(dirname "$0")/wiki/scripts/dist_build.sh" "$@"
