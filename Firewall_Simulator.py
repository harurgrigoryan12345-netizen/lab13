import psutil
import json
import datetime
from collections import defaultdict

# Firewall rules
firewall_rules = {
    "blocked_in": set(),
    "blocked_out": set()
}

# Traffic counter
traffic_count = defaultdict(int)

# Known ports
PORT_PROTOCOLS = {
    80: "HTTP",
    443: "HTTPS",
    21: "FTP",
    22: "SSH",
    23: "TELNET"
}


# 🔹 Scan open ports
def scan_ports():
    connections = psutil.net_connections()
    open_ports = set()

    for conn in connections:
        if conn.laddr:
            port = conn.laddr.port
            open_ports.add(port)
            traffic_count[port] += 1

    return list(open_ports)


# 🔹 Detect protocol
def detect_protocol(port):
    return PORT_PROTOCOLS.get(port, "TCP/UDP")


# 🔹 Block port
def block_port(port, direction="in"):
    firewall_rules[f"blocked_{direction}"].add(port)
    print(f"[BLOCKED] Port {port} ({direction})")


# 🔹 Unblock port
def unblock_port(port, direction="in"):
    firewall_rules[f"blocked_{direction}"].discard(port)
    print(f"[UNBLOCKED] Port {port} ({direction})")


# 🔹 Top used ports
def top_ports(n=5):
    return sorted(traffic_count.items(), key=lambda x: x[1], reverse=True)[:n]


# 🔹 Save log
def save_log():
    data = {
        "time": str(datetime.datetime.now()),
        "open_ports": scan_ports(),
        "top_ports": top_ports(),
        "firewall_rules": {
            "blocked_in": list(firewall_rules["blocked_in"]),
            "blocked_out": list(firewall_rules["blocked_out"])
        }
    }

    filename = f"firewall_log_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.json"

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

    print(f"[SAVED] {filename}")


# 🔹 Show status
def show_status():
    print("\n===== OPEN PORTS =====")
    for p in scan_ports():
        print(f"Port {p} -> {detect_protocol(p)}")

    print("\n===== TOP PORTS =====")
    for p, c in top_ports():
        print(f"Port {p} -> {c} hits")

    print("\n===== BLOCKED =====")
    print("IN :", firewall_rules["blocked_in"])
    print("OUT:", firewall_rules["blocked_out"])


# 🔷 MAIN MENU
def main():
    while True:
        print("\n====== FIREWALL MENU ======")
        print("1. Scan ports")
        print("2. Block port (IN)")
        print("3. Unblock port (IN)")
        print("4. Show status")
        print("5. Save log")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            print(scan_ports())

        elif choice == "2":
            port = int(input("Enter port: "))
            block_port(port)

        elif choice == "3":
            port = int(input("Enter port: "))
            unblock_port(port)

        elif choice == "4":
            show_status()

        elif choice == "5":
            save_log()

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()