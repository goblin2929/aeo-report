set -eo pipefail
W=/Users/ekiriandra/seo-projects/aeo-report/data/gofreight/2026-11/work
cd $W
python3 make_writer_nov.py
python3 build_nov_report.py | tail -1
python3 write_nov_report.py | tail -1
python3 apply_core17_nov.py | tail -1
python3 postfix_nov.py
