# ITA03 - Mobile Computing LAB

- **Name:** K. Showkath Ali
- **Register No.:** 192324224
- **Course:** Mobile Computing (`ITA03 - Mobile Computing LAB`)

This repository contains all **27 Mobile Computing Lab Experiments** as individual 2-page PDF lab records (`lab 1.pdf` – `lab 27.pdf`), complete with **Aim**, **Software Required**, **Diagram**, and **Result**, along with executable **Python simulations** (Labs 16–21) and **OMNeT++ / Simu5G / INET & Wireshark** network models (Labs 22–27).

---

## Lab Index (1–27)

### Part A — Figma Interactive Diagrams, Flowcharts, Prototypes & Wireframes (Labs 1–15)

| Lab | Category | Title | PDF Record |
|---:|---|---|---|
| 1 | Interactive Diagrams | Components of a Basic Cellular System | [lab 1.pdf](lab%201.pdf) |
| 2 | Interactive Diagrams | Evolution from 1G to 5G Cellular Networks | [lab 2.pdf](lab%202.pdf) |
| 3 | Flowcharts | Operation of Network Switching Subsystem (NSS) | [lab 3.pdf](lab%203.pdf) |
| 4 | Flowcharts | Operation of General Packet Radio Service (GPRS) | [lab 4.pdf](lab%204.pdf) |
| 5 | Visual Representations | Key Elements of Mobile Network Protocol Stacks | [lab 5.pdf](lab%205.pdf) |
| 6 | Visual Representations | Differences Between Multiple Access Techniques | [lab 6.pdf](lab%206.pdf) |
| 7 | Simulation | Handoff Scenario Simulation in a Mobile Network | [lab 7.pdf](lab%207.pdf) |
| 8 | Infographics | Concept of Public Land Mobile Network (PLMN) | [lab 8.pdf](lab%208.pdf) |
| 9 | Infographics | Mobile Communication vs. Mobile Computing | [lab 9.pdf](lab%209.pdf) |
| 10 | UI Prototypes | Mobile Station UI Prototype (Connectivity & Convenience) | [lab 10.pdf](lab%2010.pdf) |
| 11 | UI Prototypes | GSM Service User Interface Prototype | [lab 11.pdf](lab%2011.pdf) |
| 12 | UI Prototypes | Cellular System Performance Criteria Dashboard | [lab 12.pdf](lab%2012.pdf) |
| 13 | Wireframes | Mobile Application Wireframe with Localization Features | [lab 13.pdf](lab%2013.pdf) |
| 14 | Wireframes | Mobile Application Wireframe with Security Measures | [lab 14.pdf](lab%2014.pdf) |
| 15 | Wireframes | Wireframe Addressing Ad Hoc Wireless Network Challenges | [lab 15.pdf](lab%2015.pdf) |

### Part B — Python Cellular & Wireless Simulations (Labs 16–21)

| Lab | Title | Source Code | PDF Record |
|---:|---|---|---|
| 16 | Free-Space Path Loss and Received Power | [lab_16_fspl.py](code/python/lab_16_fspl.py) | [lab 16.pdf](lab%2016.pdf) |
| 17 | Frequency (Co-channel) Reuse: Cluster Size, Capacity and S/I | [lab_17_frequency_reuse.py](code/python/lab_17_frequency_reuse.py) | [lab 17.pdf](lab%2017.pdf) |
| 18 | Call Blocking Probability using the Erlang B Formula | [lab_18_erlang_b.py](code/python/lab_18_erlang_b.py) | [lab 18.pdf](lab%2018.pdf) |
| 19 | Handoff Simulation with Hysteresis | [lab_19_handoff_hysteresis.py](code/python/lab_19_handoff_hysteresis.py) | [lab 19.pdf](lab%2019.pdf) |
| 20 | Code Division Multiple Access (CDMA): Spreading and Despreading | [lab_20_cdma.py](code/python/lab_20_cdma.py) | [lab 20.pdf](lab%2020.pdf) |
| 21 | Effect of OFDMA Downlink Scheduler on User Throughput and Fairness | [lab_21_ofdma.py](code/python/lab_21_ofdma.py) | [lab 21.pdf](lab%2021.pdf) |

### Part C — OMNeT++ & Wireshark Network Analysis (Labs 22–27)

| Lab | Title | Configuration / Filters | PDF Record |
|---:|---|---|---|
| 22 | Mobility and Handover in a Multi-Cell 5G/LTE Network | [code/omnet/lab_22](code/omnet/lab_22) | [lab 22.pdf](lab%2022.pdf) |
| 23 | Cellular Protocol Analysis with Wireshark (GSM, GTP, S1AP, NGAP) | [wireshark_cellular_filters.md](code/omnet/lab_23/wireshark_cellular_filters.md) | [lab 23.pdf](lab%2023.pdf) |
| 24 | Mobile IP and Mobility Signaling | [code/omnet/lab_24](code/omnet/lab_24) | [lab 24.pdf](lab%2024.pdf) |
| 25 | Ad Hoc Routing: Proactive (DSDV) versus Reactive (AODV) | [code/omnet/lab_25](code/omnet/lab_25) | [lab 25.pdf](lab%2025.pdf) |
| 26 | Capturing Simulation Traffic in Wireshark | [omnetpp.ini](code/omnet/lab_26/omnetpp.ini) | [lab 26.pdf](lab%2026.pdf) |
| 27 | Mini Project: Performance Evaluation of a Cellular Network | [code/omnet/lab_27](code/omnet/lab_27) | [lab 27.pdf](lab%2027.pdf) |

---

## Running the Python Simulations

```bash
python3 code/python/lab_16_fspl.py
python3 code/python/lab_17_frequency_reuse.py
python3 code/python/lab_18_erlang_b.py
python3 code/python/lab_19_handoff_hysteresis.py
python3 code/python/lab_20_cdma.py
python3 code/python/lab_21_ofdma.py
```
