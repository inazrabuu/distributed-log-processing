from python:3.10-slim

WORKDIR /parser

RUN pip install requests

COPY parser.py .
COPY entrypoint.sh .

RUN chmod +x entrypoint.sh

CMD ["/parser/entrypoint.sh"]