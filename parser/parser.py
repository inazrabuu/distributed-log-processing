import time
import requests
import json
import os
import re
from datetime import datetime

PIPE_PATH = "/pipe/app.log.fifo"
LOG_PATH = "/logs/parse.jsonl"

os.makedirs("/logs", exist_ok=True)

LOKI_URL = "http://loki:3100/loki/api/v1/push"
def push_to_loki(log: dict):
  payload = {
    "streams": [
      {
        "stream": {"job": "app"},
        "values": [
          [str(int(time.time() * 1e9)), json.dumps(log)]
        ]
      }
    ]
  }
  resp = requests.post(
    LOKI_URL, 
    headers={"Content-Type": "application/json"},
    data=json.dumps(payload)
  )
  print(resp.status_code, resp.text)

#log format regex
pattern = re.compile(
  r"(?P<timestamp>\S+)\s+(?P<service>\S+)\s+(?P<status>\d+)\s+(?P<response>\d+)ms\s+(?P<version>\S+)\s+(?P<user>\S+)\s+(?P<trx>\S+)"
)

print("parser started, waiting for the pipe stream ...")

with open(PIPE_PATH, "r") as stream, open(LOG_PATH, "a") as out:
  for line in stream:
    line = line.strip()
    match = pattern.match(line)
    if not match:
      continue


    d = match.groupdict()
    d["status"] = int(d["status"])
    d["response"] = int(d["response"])
    d["error"] = d["status"] >= 400
    d["timestamp_parsed"] = datetime.now().isoformat()

    push_to_loki(d)

    # this is needed for the assignment purpose, otherwise can be skipped 
    # as it is pushed to Loki already
    out.write(json.dumps(d) + "\n")
    out.flush()