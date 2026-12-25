#!/bin/sh
set -eu
cd "$(dirname "$0")"
git pull --ff-only
docker compose pull
docker compose up -d
docker image prune -f
