#!/usr/bin/env python3
from scapy.all import *
import socket
import os

HA_IP = os.getenv("HA_IP", "192.168.1.2")
SWITCHER_IP = os.getenv("SWITCHER_IP", "192.168.2.3")
INTERFACE = os.getenv("INTERFACE", "eth0")
UDP_PORTS = [
    int(p) for p in os.getenv("UDP_PORTS", "10002,10003,20002,20003").split(",")
]

sockets = {port: socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for port in UDP_PORTS}


def relay_packet(pkt):
    if (
        IP in pkt
        and UDP in pkt
        and pkt[IP].src == SWITCHER_IP
        and pkt[UDP].dport in UDP_PORTS
    ):
        port = pkt[UDP].dport
        payload = bytes(pkt[UDP].payload)
        try:
            sockets[port].sendto(payload, (HA_IP, port))
            print(f"✓ {HA_IP}:{port} ← {len(payload)}B from {SWITCHER_IP}")
        except Exception as e:
            print(f"✗ Port {port}: {e}")


print(f"Switcher UDP Relay")
print(f"Interface: {INTERFACE}")
print(f"Source: {SWITCHER_IP}")
print(f"Destination: {HA_IP}")
print(f"Ports: {UDP_PORTS}")
print("-" * 50)

sniff(iface=INTERFACE, filter=f"udp and src {SWITCHER_IP}", prn=relay_packet, store=0)
