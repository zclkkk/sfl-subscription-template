import ipaddress
import json
import sys


def relay_networks(config):
    if not config.get("success") or not config.get("pops"):
        raise ValueError("Valve returned no Steam Datagram Relay configuration")

    addresses = {
        ipaddress.IPv4Address(relay["ipv4"])
        for region in config["pops"].values()
        for relay in region.get("relays", [])
    }
    if not addresses or any(not address.is_global for address in addresses):
        raise ValueError("Valve returned an empty or invalid public relay list")

    return [f"{address}/32" for address in sorted(addresses)]


def main():
    networks = relay_networks(json.load(sys.stdin))
    rule_set = {"version": 1, "rules": [{"ip_cidr": networks}]}
    json.dump(rule_set, sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
