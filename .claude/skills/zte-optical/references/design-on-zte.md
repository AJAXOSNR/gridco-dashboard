# Designing on ZTE Optical Platforms

Run the vendor-neutral design first (`tse` → transmission). Then map each decision here. Items marked **[confirm in ZTE docs]** depend on board type and software version.

## 1. Platform per node type

| Node | Candidate (public pages) | Why |
|---|---|---|
| Unconditioned or harsh substation room | ZXMP M721 **CX61A(E)** | -25 to 65 °C rated, 1U-class box (55 mm) |
| Substation / regional aggregation, mixed E1/SDH + Ethernet | ZXMP M721 CX63A(E)/DX63(E) or CX66A(E) | E1 and STM-n clients; ODUk/PKT/VC/fgOTN/OSU cross-connect; 2–9 degree ROADM |
| Backbone hub, many directions | ZXONE 9700 with OX42 OXC | 16/32-degree OXC; up to 64T electrical cross-connect |
| Backbone line sites / smaller core | ZXONE 9700 transmission subracks (NXG0/NXG1/NX41) | Smaller footprint. Confirm which functions each subrack supports. |
| DC / disaster-recovery interconnect | ZXONE 7000 | 2U, 12.8T, 100–800G line |

Confirm E1 port density per board and per subrack for M721, because the public page doesn't state it **[confirm in ZTE docs: hardware manual]**.

## 2. Unified cross-connect and small-granularity services

- M721 and ZXONE 9700 both cross-connect **ODUk / PKT / VC / fgOTN / OSU**. One box replaces separate SDH, packet and OTN layers.
- **For utility production services** (teleprotection, SCADA/RTU, PMU, dispatch voice):
  - Carry E1/C37.94-type services on VC or fgOTN/OSU hard pipes, not on packet. Hard pipes give deterministic latency and isolation.
  - Check end-to-end support. Every NE on the path must support the same container type (fgOTN vs OSU) at a compatible software level **[confirm in ZTE docs]**.
  - Budget latency (fibre about 5 µs/km plus equipment) and keep forward and return paths symmetric for current-differential protection.

## 3. Optical layer

- **Grid:** M721 supports 40/48/80/96 channels and flex grid. ZXONE 9700 supports C6 + L6 THz. Use fixed 100/50 GHz for most utility rings, and flex grid only for mixed high-baud 400G+/800G.
- **ROADM (M721):** 2–9 degrees; colored/colorless, directional/directionless. In utility rings, two-degree nodes rarely need colorless or directionless, so don't over-specify.
- **OXC (ZXONE 9700):** for hubs where several rings or routes meet. It reduces fibre patching and supports later degree growth (16/32, upgradable to 40+).
- **C+L:** only when C-band capacity is exhausted. Account for SRS power tilt and dummy-light filling, managed by APO. Extra amplifiers need power and space at sites.
- **Reach and OSNR:** get transmit power, receive sensitivity, required OSNR per rate/modulation, amplifier specs and maximum ROADM/OXC pass-throughs from ZTE. Require ZTE's planning-tool output for the actual route at tender stage. Use the white-paper modulation guidance in `products.md` for sanity checks only.

## 4. Optical power management — APO

- **APO** (automatic power optimisation) is listed for M721 and described in the 400G white paper. It runs iterative OMS-level adjustment of inter-band gain, in-band slope and WSS channel attenuation.
- **Commissioning:** let APO converge before taking acceptance measurements. Record per-channel power, OSNR and pre-FEC BER as the baseline.
- **Adding or removing wavelengths:** use the NMS-driven procedure so APO rebalances. Avoid manual gain changes on live systems unless the procedure calls for them **[confirm in ZTE docs]**.
- **Built-in OTDR (M721):** use it for remote fibre-fault location on OPGW/ADSS spans, and correlate the distances with GIS tower/pole records.

## 5. Protection

- The public pages state "equipment-level and network-level protection" without listing mechanisms. Standard options to require and confirm **[confirm in ZTE docs: feature/protection guide]**:
  - OTS-level optical line protection (OLP) across physically diverse routes
  - OCh / client 1+1
  - ODUk SNCP
  - VC-level SNCP / MSP for SDH services
  - ERPS (G.8032) or MPLS-TP protection for packet
  - ASON/WSON control-plane restoration
- **Teleprotection:** fixed 1+1 hard protection with known switch time and controlled asymmetry. Keep these services out of control-plane rerouting, or pin their paths.
- Equipment redundancy (control, power, fans, cross-connect) per node class.

## 6. Synchronisation

- M721 supports clock synchronisation and **1588v2** time sync (4G/5G precision).
- **For utilities:**
  - Distribute frequency (SyncE/SDH) and phase/time (PTP) where substations need it, e.g. IEC 61850-9-3 PTP for process bus or PMUs.
  - Define grandmaster locations and holdover requirements.
  - Confirm the PTP profiles supported (e.g. G.8275.1/.2, power profile) **[confirm in ZTE docs]**.

## 7. Management (ZENIC ONE)

- ZTE lists **ZENIC ONE R10 / R22** under Management and Control. Confirm with ZTE which release manages the ZXONE/ZXMP NEs, and the NE software it requires. Older deployments may use earlier ZTE NMS generations.
- **Plan the DCN:**
  - In-band OSC/GCC and/or out-of-band, with redundant gateway NEs
  - IP plan, segregation from OT networks
- **Northbound:** ZXONE 7000 offers SNMP, Telemetry and LLDP. Confirm SNMP/NETCONF/RESTCONF/TAPI support at NMS level for umbrella-NMS or SOC integration **[confirm in ZTE docs]**. ZTE has announced TAPI standards work.
- **Security:**
  - Role-based access, no default credentials, syslog to the SOC, NTP from the utility time source.
  - Evaluate quantum-encryption and line-encryption options (ZXONE 9700) for services on third-party fibre.

## 8. Deliverables by stage

- **Concept:** platform per node type with reasoning.
- **Tender:** requirements plus compliance matrix. Require ZTE's planning output, protection switch-time spec, fgOTN/OSU interop statement, sync profile list and NMS northbound interface list.
- **Engineering:** subrack and board configuration (from ZTE docs), wavelength plan, service matrix with protection per service, DCN plan, sync plan, commissioning and acceptance plan with APO and OTDR baseline.
