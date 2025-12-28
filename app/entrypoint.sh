#!/bin/sh

mkfifo -m 0666 /pipe/app.log.fifo 2>/dev/null || true

/app/app > /pipe/app.log.fifo