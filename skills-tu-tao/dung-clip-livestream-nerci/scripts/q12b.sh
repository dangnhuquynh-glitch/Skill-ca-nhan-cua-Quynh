cd /home/claude
for id in "$@"; do
  python3 specs/H$id.py build > /dev/null 2>&1; python3 specs/H$id.py render > logs12/H$id.log 2>&1 && rm -rf h$id
  echo "done $id $?" >> logs12/queue.log
done
