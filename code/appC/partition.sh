#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
cd build/moss_run
iqtree3 -s moss8.fasta -p parts.nex -m JC -wpl --prefix parted
