Microsoft Windows [Version 10.0.26300.10251]
(c) Microsoft Corporation. All rights reserved.

C:\Users\admal>ipconfig

Windows IP Configuration


Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . : mshome.net
   Link-local IPv6 Address . . . . . : fe80::ab3:86ca:5b52:e8d7%6
   IPv4 Address. . . . . . . . . . . : 192.168.137.103
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.137.1

Ethernet adapter Bluetooth Network Connection:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

C:\Users\admal>ipconfig/all

Windows IP Configuration

   Host Name . . . . . . . . . . . . : DESKTOP-DOG2SEI
   Primary Dns Suffix  . . . . . . . :
   Node Type . . . . . . . . . . . . : Mixed
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No

Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter
   Physical Address. . . . . . . . . : 4A-45-E6-33-99-8B
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter #2
   Physical Address. . . . . . . . . : 4E-45-E6-33-99-8B
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . : mshome.net
   Description . . . . . . . . . . . : Realtek RTL8852BE WiFi 6 802.11ax PCIe Adapter
   Physical Address. . . . . . . . . : 48-45-E6-33-99-8B
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::ab3:86ca:5b52:e8d7%6(Preferred)
   IPv4 Address. . . . . . . . . . . : 192.168.137.103(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . : 22 December 2026 11:54:51
   Lease Expires . . . . . . . . . . : 29 December 2026 12:13:32
   Default Gateway . . . . . . . . . : 192.168.137.1
   DHCP Server . . . . . . . . . . . : 192.168.137.1
   DHCPv6 IAID . . . . . . . . . . . : 105399782
   DHCPv6 Client DUID. . . . . . . . : 00-01-01-00-30-D5-34-CB-48-45-E6-33-99-8B
   DNS Servers . . . . . . . . . . . : fe80::b392:e204:ab54:2cf4%6
                                       192.168.137.1
   NetBIOS over Tcpip. . . . . . . . : Enabled
   Connection-specific DNS Suffix Search List :
                                       mshome.net

Ethernet adapter Bluetooth Network Connection:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Bluetooth Device (Personal Area Network)
   Physical Address. . . . . . . . . : 48-45-E6-33-99-8C
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

C:\Users\admal>ping 127.0.0.1

Pinging 127.0.0.1 with 32 bytes of data:
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128

Ping statistics for 127.0.0.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\Users\admal>ping 192.168.1.1

Pinging 192.168.1.1 with 32 bytes of data:
Request timed out.
Request timed out.
Request timed out.
Request timed out.

Ping statistics for 192.168.1.1:
    Packets: Sent = 4, Received = 0, Lost = 4 (100% loss),

C:\Users\admal>ping 8.8.8.8

Pinging 8.8.8.8 with 32 bytes of data:
Reply from 8.8.8.8: bytes=32 time=37ms TTL=114
Reply from 8.8.8.8: bytes=32 time=39ms TTL=114
Reply from 8.8.8.8: bytes=32 time=94ms TTL=114
Reply from 8.8.8.8: bytes=32 time=34ms TTL=114

Ping statistics for 8.8.8.8:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 34ms, Maximum = 94ms, Average = 51ms

C:\Users\admal>nslooup google.com
'nslooup' is not recognized as an internal or external command,
operable program or batch file.

C:\Users\admal>nslookup google.com
Server:  Renuka
Address:  fe80::b392:e204:ab54:2cf4

Non-authoritative answer:
Name:    google.com
Addresses:  2404:6800:4000:101f::64
          2404:6800:4000:101f::71
          2404:6800:4000:101f::65
          2404:6800:4000:101f::66
          192.178.174.101
          192.178.174.100
          192.178.174.102
          192.178.174.138
          192.178.174.113
          192.178.174.139


C:\Users\admal>tracert google.com

Tracing route to google.com [192.178.174.101]
over a maximum of 30 hops:

  1     5 ms     3 ms     8 ms  Renuka.mshome.net [192.168.137.1]
  2  Renuka.mshome.net [192.168.137.1]  reports: Destination net unreachable.

Trace complete.

C:\Users\admal>getmac

Physical Address    Transport Name
=================== ==========================================================
48-45-E6-33-99-8C   Media disconnected
48-45-E6-33-99-8B   \Device\Tcpip_{6B2697EE-05A8-442A-9474-D59603FACF91}

C:\Users\admal>