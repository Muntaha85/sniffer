from scapy.all import sniff
from scapy.all import IP, TCP, UDP


def packet_callback(packet):
    if IP in packet:
       source_ip = packet[IP].src   
       destination_ip = packet[IP].dst
       protocol = packet[IP].proto

       print(f"\n[Ip Packet] {source_ip} -> {destination_ip}")
       print(f"Protocol ID: {protocol}")

       if TCP in packet:
          source_port = packet[TCP].sport
          destination_port = packet[TCP].dport
         
          print(f"[TCP] {source_port} Dst Port {destination_port}")

          if destination_port == 80 or source_port == 80:
             if packet.haslayer('Raw'):
                 http_payload = packet['Raw'].load
                 try:
                     print(f" [HTTP data] {http_payload.decode('utf-8')}")
                 except UnicodeDecodeError:
                     print(" [HTTP data] Binary or encrypted content")
          elif UDP in packet:
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport
            print(f"[UDP] Src Port {source_port} Dst Port {destination_port}")

    else:
         print(f"[Non IP Packet] {packet.summary()}")

def main():
    print ("Starting packet capture with filter...")

    filter_string = "tcp port 80 or tcp port 443"

    print(f"applying filter: {filter_string}")

    sniff(filter=filter_string, prn=packet_callback)

    print ("captur finished.")

if __name__ == "__main__":
    main()


   