#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
mkdir -p build/quartet
iqtree3 -s source/zh/quartet.fasta -m JC -seed 2026 --prefix build/quartet/quartet
