#!/usr/bin/env bash
# ==============================================================================
# EnviroMesh — Docker Compose Compatibility Helper
# ==============================================================================
# Source this file in any script that needs to call docker compose:
#   source "$(dirname "${BASH_SOURCE[0]}")/dc_compat.sh"
#
# Then replace every 'docker compose ...' call with 'dc ...'
#
# Works with:
#   - Docker Compose v2 plugin  : docker compose ...
#   - Docker Compose v1 standalone: docker-compose ...
# ==============================================================================

# Detect which docker compose variant is available and define a dc() wrapper.
if docker compose version >/dev/null 2>&1; then
    # v2 plugin available
    dc() { docker compose "$@"; }
elif command -v docker-compose >/dev/null 2>&1; then
    # v1 standalone (common on older Raspberry Pi OS)
    dc() { docker-compose "$@"; }
else
    dc() {
        echo "ERROR: Docker Compose is not installed." \
             "Install 'docker-compose' (v1) or the Docker Compose plugin (v2)." >&2
        exit 1
    }
fi

# Export so sub-shells can use it too
export -f dc 2>/dev/null || true
