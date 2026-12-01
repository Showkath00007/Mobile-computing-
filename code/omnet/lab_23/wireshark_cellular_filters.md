# Experiment 23: Cellular Protocol Analysis with Wireshark (GSM, GTP, S1AP, NGAP)
# Course: ITA03 - Mobile Computing LAB | Author: K. Showkath Ali (192324224)

## Wireshark Display Filters & Dissectors
1. GSM A-Interface / Um (LAPDm, RR, MM, CC):
   - Filter: `gsm_a.dtap || gsm_a.bssmap || lapdm`
   - Key Messages: `Location Updating Request`, `Paging Request`, `Ciphering Mode Command`, `Setup`

2. GPRS Tunneling Protocol (GTPv1-U / GTPv2-C on UDP 2152 / 2123):
   - Filter: `gtp || gtpv2`
   - Key Fields: `gtp.teid` (Tunnel Endpoint Identifier), `gtpv2.message_type == 32` (Create Session Request)

3. LTE Control Plane — S1 Application Protocol (S1AP over SCTP 36412):
   - Filter: `s1ap`
   - Key Procedures: `InitialUEMessage`, `InitialContextSetupRequest`, `HandoverRequired`, `PathSwitchRequest`

4. 5G NR Control Plane — NG Application Protocol (NGAP over SCTP 38412):
   - Filter: `ngap`
   - Key Procedures: `NGSetupRequest`, `InitialUEMessage` (Registration Request), `PDUSessionResourceSetupRequest`, `HandoverRequest`

## TShark CLI Extraction Example
```bash
tshark -r cellular_trace.pcapng -Y "ngap || s1ap || gtpv2 || gsm_a.dtap" \
  -T fields -e frame.number -e frame.time_relative -e ip.src -e ip.dst -e _ws.col.Protocol -e _ws.col.Info
```
