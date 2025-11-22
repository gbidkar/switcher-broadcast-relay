# Switcher UDP Relay for Home Assistant

Relays Switcher device UDP broadcasts across VLANs to enable Home Assistant auto-discovery.

## Problem

Switcher devices broadcast UDP packets to `255.255.255.255` for discovery. These broadcasts don't cross VLANs, preventing Home Assistant from discovering devices on different network segments.
Unless you have fancy software on your router that supports UDP forwarding, you gotta DIY something yourself :sunglasses: .

## Solution

This relay captures Switcher broadcasts and forwards them as unicast packets directly to your Home Assistant instance.

## Configuration

Edit `docker-compose.yml`:

| Variable | Description | Default |
|----------|-------------|---------|
| `HA_IP` | Home Assistant IP address | `192.168.1.2` |
| `SWITCHER_IP` | Switcher device IP address | `192.168.2.2` |
| `INTERFACE` | Network interface to monitor | `eth0` |
| `UDP_PORTS` | Comma-separated ports to relay | `10002,10003,20002,20003` |

## Usage

```bash
# Clone and configure
git clone <your-repo>
cd switcher-relay
nano docker-compose.yml  # Add IP Env Vars

# Start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## Requirements

- Docker & Docker Compose
- Host network mode access

## Finding Your Network Interface

```bash
ip addr show
```

## Snooping if the relay is working properly

Get inside the container of home assistant, and run:

`tcpdump -i any -n udp port 20002 or udp port 20003 or udp port 10002 or udp port 10003`

## License

MIT

## References

- <https://community.home-assistant.io/t/tcpdump-installation/250287/4>
- <https://github.com/home-assistant/core/issues/95537>
- <https://www.home-assistant.io/integrations/switcher_kis/#notes>
