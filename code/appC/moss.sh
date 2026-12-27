#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
mkdir -p build
python3 source/zh/lab/tree_workflow.py --out build/moss_run
