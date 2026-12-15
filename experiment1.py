Microsoft Windows [Version 10.0.26300.9974]
(c) Microsoft Corporation. All rights reserved.

C:\Users\chint>ipconfig

Windows IP Configuration


Ethernet adapter Ethernet:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Ethernet adapter vEthernet (WSL (Hyper-V firewall)):

   Connection-specific DNS Suffix  . :
   Link-local IPv6 Address . . . . . : fe80::37a4:a02:f643:4ae%38
   IPv4 Address. . . . . . . . . . . : 172.30.128.1
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Default Gateway . . . . . . . . . :

Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . :
   Link-local IPv6 Address . . . . . : fe80::add:2f0e:2c9d:9f49%13
   IPv4 Address. . . . . . . . . . . : 10.10.6.188
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Default Gateway . . . . . . . . . : 10.10.0.1

C:\Users\chint>ipconfig/all

Windows IP Configuration

   Host Name . . . . . . . . . . . . : kavya
   Primary Dns Suffix  . . . . . . . :
   Node Type . . . . . . . . . . . . : Mixed
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No

Ethernet adapter Ethernet:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Realtek PCIe GbE Family Controller
   Physical Address. . . . . . . . . : 84-BA-59-DD-50-0E
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Ethernet adapter vEthernet (WSL (Hyper-V firewall)):

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Hyper-V Virtual Ethernet Adapter
   Physical Address. . . . . . . . . : 00-15-5D-59-38-53
   DHCP Enabled. . . . . . . . . . . : No
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::37a4:a02:f643:4ae%38(Preferred)
   IPv4 Address. . . . . . . . . . . : 172.30.128.1(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Default Gateway . . . . . . . . . :
   DHCPv6 IAID . . . . . . . . . . . : 637539677
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-30-1B-14-21-84-BA-59-DD-50-0E
   NetBIOS over Tcpip. . . . . . . . : Enabled

Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter
   Physical Address. . . . . . . . . : 26-B2-B9-CF-24-C9
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter #2
   Physical Address. . . . . . . . . : 2A-B2-B9-CF-24-C9
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Realtek 8852CE WiFi 6E PCI-E NIC
   Physical Address. . . . . . . . . : 24-B2-B9-CF-24-C9
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::add:2f0e:2c9d:9f49%13(Preferred)
   IPv4 Address. . . . . . . . . . . : 10.10.6.188(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Lease Obtained. . . . . . . . . . : 15 December 2026 17:51:47
   Lease Expires . . . . . . . . . . : 16 December 2026 00:03:46
   Default Gateway . . . . . . . . . : 10.10.0.1
   DHCP Server . . . . . . . . . . . : 10.10.0.1
   DHCPv6 IAID . . . . . . . . . . . : 119845561
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-30-1B-14-21-84-BA-59-DD-50-0E
   DNS Servers . . . . . . . . . . . : 119.235.48.3
                                       119.235.48.2
                                       8.8.8.8
   NetBIOS over Tcpip. . . . . . . . : Enabled

C:\Users\chint>ping 127.168.1.1

Pinging 127.168.1.1 with 32 bytes of data:
Reply from 127.168.1.1: bytes=32 time<1ms TTL=128
Reply from 127.168.1.1: bytes=32 time<1ms TTL=128
Reply from 127.168.1.1: bytes=32 time<1ms TTL=128
Reply from 127.168.1.1: bytes=32 time<1ms TTL=128

Ping statistics for 127.168.1.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\Users\chint>ping 127.0.0.1

Pinging 127.0.0.1 with 32 bytes of data:
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128

Ping statistics for 127.0.0.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\Users\chint>ping 8.8.8.8

Pinging 8.8.8.8 with 32 bytes of data:
Reply from 8.8.8.8: bytes=32 time=38ms TTL=116
Reply from 8.8.8.8: bytes=32 time=33ms TTL=116
Reply from 8.8.8.8: bytes=32 time=22ms TTL=116
Reply from 8.8.8.8: bytes=32 time=23ms TTL=116

Ping statistics for 8.8.8.8:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 22ms, Maximum = 38ms, Average = 29ms

C:\Users\chint>nslookup google.com
DNS request timed out.
    timeout was 2 seconds.
Server:  UnKnown
Address:  119.235.48.3

Non-authoritative answer:
Name:    google.com
Addresses:  2404:6800:4000:101f::66
          2404:6800:4000:101f::8a
          2404:6800:4000:101f::64
          2404:6800:4000:101f::8b
          192.178.174.138
          192.178.174.139
          192.178.174.100
          192.178.174.113
          192.178.174.102
          192.178.174.101


C:\Users\chint>tracert google.com

Tracing route to google.com [192.178.174.102]
over a maximum of 30 hops:

  1     6 ms     3 ms     2 ms  10.10.0.1
  2     8 ms     4 ms    48 ms  53.235.119.static-hyd.dvpl [119.235.53.129]
  3     *       53 ms    88 ms  static-1.151.194.14-tataidc.co.in [14.194.151.1]
  4    18 ms    44 ms    19 ms  10.129.226.218
  5     *        *        *     Request timed out.
  6     *        *        *     Request timed out.
  7    17 ms    19 ms    18 ms  72.14.210.20
  8    32 ms    19 ms    19 ms  lcbomo-in-f102.1e100.net [192.178.174.102]

Trace complete.

C:\Users\chint>getmac

Physical Address    Transport Name                                          
=================== ==========================================================
84-BA-59-DD-50-0E   Media disconnected                                      
24-B2-B9-CF-24-C9   \Device\Tcpip_{9D590E56-D7B2-49FB-8402-A7D8791CC587}    

C:\Users\chint>