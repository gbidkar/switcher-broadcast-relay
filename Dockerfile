FROM python:3.11-slim

RUN apt-get update && \
    apt-get install -y tcpdump libpcap-dev && \
    pip install --no-cache-dir scapy && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY relay.py .

CMD ["python3", "-u", "relay.py"]
