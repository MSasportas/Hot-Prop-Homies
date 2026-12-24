#!/bin/bash
# Reproduce cycle-1 tables. Reads the repo read-only; writes /tmp pickles and the csv/md in this folder. Order matters.
set -e; cd "$(dirname "$0")"
python3 audit1.py; python3 shadow_nhl.py; python3 replay_nhl.py; python3 replay_nhl2.py; python3 forensics.py; python3 montecarlo.py
python3 bets_not_made.py; python3 gap_calibration.py; python3 bets_not_made_nba.py; python3 nba_dense.py; python3 lab_tracks.py; python3 combine_experiments.py
