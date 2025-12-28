#!/bin/bash

if [ ! -p /pipe/app.log.fifo ]; then
  mkfifo /pipe/app.log.fifo
fi

python3 /parser/parser.py