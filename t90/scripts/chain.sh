while pgrep -f "build2.py r$" >/dev/null; do sleep 5; done
python3 build2.py r >> r.log 2>&1
python3 long.py r >> l.log 2>&1
echo ALLDONE >> l.log
