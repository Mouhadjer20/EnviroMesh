#!/usr/bin/env bash
# ==============================================================================
# EnviroMesh — Root Installation & Setup Entrypoint
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ------------------------------------------------------------------------------
# Auto-update: pull latest code from the remote branch before doing anything.
# Skipped if --no-pull flag is passed, or if the directory is not a git repo.
# ------------------------------------------------------------------------------
SKIP_PULL=false
for arg in "$@"; do
    [ "$arg" = "--no-pull" ] && SKIP_PULL=true
done

if [ "${SKIP_PULL}" = false ] && git -C "${SCRIPT_DIR}" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    echo "Fetching latest EnviroMesh code from remote..."
    git -C "${SCRIPT_DIR}" fetch origin 2>&1 || true
    CURRENT_BRANCH="$(git -C "${SCRIPT_DIR}" rev-parse --abbrev-ref HEAD 2>/dev/null || echo "")"
    if [ -n "${CURRENT_BRANCH}" ] && git -C "${SCRIPT_DIR}" show-ref --verify --quiet "refs/remotes/origin/${CURRENT_BRANCH}"; then
        git -C "${SCRIPT_DIR}" pull --ff-only origin "${CURRENT_BRANCH}" 2>&1 || \
            echo "  Warning: Could not fast-forward pull (local changes may exist). Continuing with current code."
    fi
    echo ""
fi

# Ensure certs/ and security directories exist and TLS certs are provisioned
mkdir -p "${SCRIPT_DIR}/certs" "${SCRIPT_DIR}/raspberry_pi/gateway/certs" "${SCRIPT_DIR}/raspberry_pi/core/emqx/certs"
if [ -f "${SCRIPT_DIR}/scripts/generate_certs.sh" ]; then
    bash "${SCRIPT_DIR}/scripts/generate_certs.sh" >/dev/null 2>&1 || true
fi

# Ensure single root .env is linked to partition directories for docker-compose
mkdir -p "${SCRIPT_DIR}/raspberry_pi/core" "${SCRIPT_DIR}/raspberry_pi/gateway"
ln -sf ../../.env "${SCRIPT_DIR}/raspberry_pi/core/.env"
ln -sf ../../.env "${SCRIPT_DIR}/raspberry_pi/gateway/.env"

exec bash "${SCRIPT_DIR}/scripts/setup_env.sh" "$@"

