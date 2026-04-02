#!/usr/bin/env bash
set -euo pipefail

pytest -m smoke -n auto
