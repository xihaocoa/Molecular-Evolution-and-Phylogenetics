#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
cd build/moss_run
iqtree3 -s slow.fasta -m JC -te slow_subst.nwk -blfix -wsl --prefix sfix
iqtree3 -s fast.fasta -m JC -te fast_subst.nwk -blfix -wsl --prefix ffix
iqtree3 -s moss8.fasta -m JC -seed 2026 --prefix pooled
