# port_facts.py
# Calculate possible TCP port numbers and IPv4 addresses using bit lengths.
# References:
# - RFC 9293 (Sec. 3.1): TCP Source and Destination Ports are 16 bits each.
# - RFC 791 (Sec. 2.3): IPv4 addresses are fixed length of four octets (32 bits).

PORT_BITS = 16
IPV4_BITS = 32

total_ports = 2 ** PORT_BITS
highest_port = (2 ** PORT_BITS) - 1
total_ipv4_addresses = 2 ** IPV4_BITS

print(f"Possible TCP port numbers: {total_ports}")
print(f"Highest TCP port number: {highest_port}")
print(f"Possible IPv4 addresses: {total_ipv4_addresses}")