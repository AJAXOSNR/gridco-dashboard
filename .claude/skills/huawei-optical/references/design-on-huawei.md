# Designing on Huawei Optical Platforms

Run the vendor-neutral design first (`tse` → transmission: route and SRLG, fibre, end-of-life link budget, protection, sync, capacity). Then map each decision here. Items marked **[confirm in HedEx]** depend on board type and software version.

## 1. Choose the layer architecture

| Layer | Huawei building blocks (public pages) | Notes |
|---|---|---|
| Fibre / OTS / OMS | DWDM line systems with C (and on E9600/OSN 9800/9800 K) L band; CWDM on most platforms | Pick grid: fixed 100/50 GHz for simple utility rings; flex grid only when ≥400G/λ or mixed baud rates are planned |
| Optical switching | ROADM/WSS-based degrees **[confirm in HedEx: board options and degree count per platform]** | For rings with few degrees, fixed OADM is cheaper and simpler |
| OTN electrical | ODUk (k=0,1,2,2e,3,4,flex) cross-connect; OSUflex on OSN 9800; fgODU/fgOTN on E6600/E9600/E9624X | Use ODU0/ODUflex for GE/10GE; fgOTN/OSU for sub-1G production services |
| SDH / VC | VC-4 / VC-3 / VC-12 cross-connect on MS-OTN platforms (e.g. E9624X 480G VC4 + 40G VC3/VC12, 384 E1 per subrack) | Keeps legacy E1 teleprotection, SCADA, PABX trunks without separate SDH boxes |
| Packet | PKT cross-connect / MPLS-TP (OSN 9800) | For Ethernet services needing statistical multiplexing |

**MS-OTN** is Huawei's term for one chassis that cross-connects ODUk, VC and packet together. Its value for a utility is retiring separate SDH and packet layers while keeping E1/SDH tails. Check that every legacy interface type in the service matrix has a supported tributary board **[confirm in HedEx: Hardware Description]**.

## 2. Small-granularity production services: OSU and fgOTN

- **fgOTN** — fine-grain OTN, which Huawei says follows ITU-T G.709.20 (E6600 page). It carries sub-ODU0 services (E1, low-rate Ethernet) as hard-isolated OTN pipes instead of in SDH or packet.
- **OSU / OSUflex** — Huawei's optical service unit container (OSN 9800 page lists OSUflex cross-connect capacity). It serves the same purpose: small, hard-isolated, low-latency pipes.
- **Utility use:** teleprotection (differential and distance schemes), SCADA/RTU links, PMU/WAMS, dispatch voice, substation CCTV. These need deterministic latency and symmetric paths. Hard pipes beat packet for that.
- **Design checks:**
  - One-way latency budget per service, including fibre at about 5 µs/km plus equipment.
  - Forward/return path symmetry for current-differential protection (same route, same protection state).
  - Interface type (C37.94, G.703 E1, IEC 61850 GOOSE/SV over Ethernet).
  - Whether OSU/fgOTN is supported end to end on every NE in the path. Mixed generations often aren't **[confirm in HedEx]**.

## 3. Protection and restoration

| Mechanism (as named on Huawei pages) | Layer | Use |
|---|---|---|
| Optical line protection | OTS (fibre pair) | Fast switch between two diverse fibre routes. Only worth it if the routes are physically diverse (SRLG check). |
| Intra-board 1+1 / client 1+1 | OCh / client | Card or client-port protection |
| ODUk SNCP (general OTN practice) | ODU path | Per-service 1+1 at the electrical layer; the usual choice for critical utility services |
| ASON (OTN and SDH) | Control plane | Automatic rerouting after multiple fibre cuts ("prevents multiple fiber cuts" — OSN 1800; "self-healing SDH ASON" — E9624X) |
| Equipment redundancy | Node | 1+1 control boards, 1+1 power, fan redundancy (e.g. DC908) |

Rules of thumb:
- **Teleprotection:** use 1+1 hard protection with predictable switch time and controlled path asymmetry. Don't rely on ASON rerouting for it, because the restoration path can change latency and asymmetry. If ASON is enabled, pin the protection services or exclude them **[confirm in HedEx: ASON feature guide]**.
- **Bulk IT/corporate traffic:** SNCP + ASON gives good availability at lower cost.
- **Switch-time targets:** state them per service and confirm against Huawei's protection specification for the board and software version **[confirm in HedEx]**.

## 4. Optical power management

The DC908 page lists **ALS, AGC, eALC, APE, IPA**. Commonly these mean: automatic laser shutdown (safety), automatic gain control (amplifiers), enhanced automatic level control, automatic power equalisation (per-channel flatness) and intelligent power adjustment. Confirm the exact definitions, defaults and behaviour in HedEx for your platform.

Design implications:
- **Commissioning:** set span attenuation targets and let AGC/APE converge before acceptance measurements. Record per-channel power and OSNR as the baseline.
- **Adding or removing wavelengths:** these routines keep existing channels stable. Never hand-tune amplifier gain on a live system unless the procedure calls for it.
- **ALS:** keep it enabled. It's the main protection for fibre crews working on OPGW or ADSS splices.

## 5. Link and spectrum design

- Use `tse` → transmission fundamentals 03 and 06 for the loss, dispersion and OSNR method.
- **Huawei-specific inputs to get from HedEx or Huawei:**
  - Transmit power and receiver sensitivity/overload per optical module
  - Required OSNR per line rate and modulation
  - Amplifier gain range and noise figure
  - Maximum spans and maximum ROADM pass-throughs per rate
- Huawei planning is normally validated with Huawei's own planning tool and output, so ask the bidder or vendor for it at tender stage.
- **Utility spans:** OPGW repeater-less spans can be long. Check whether high-power booster or pre-amplifier configurations or Raman are needed. Each needs power and space at the substation.
- **C+L (E9600, OSN 9800, 9800 K):** only when C-band capacity is genuinely exhausted. It adds amplifier cost and stimulated Raman scattering power tilt.

## 6. Management design (iMaster NCE-T)

- **DCN:**
  - Plan in-band (OSC/GCC) and/or out-of-band management with redundant gateway NEs.
  - Keep management traffic segregated from operational technology (OT) traffic, as the utility's cybersecurity policy requires.
- **NCE-T features worth using in a utility (public page):**
  - Intent-based provisioning with protection type
  - Latency visibility for teleprotection paths
  - SLA views
  - Fibre-health prediction from optical performance trends
- **Local access:**
  - Web LCT / CLI for commissioning (WebGUI and CLI are listed for DC908).
  - Northbound SNMP or NETCONF to the utility's umbrella NMS or SCADA alarm system.
- **Security:**
  - Role-based accounts, no shared default passwords, syslog to the security operations centre (SOC), NTP from the utility's time source.
  - AES-256 line encryption where offered (DC908) for services crossing third-party fibre.

## 7. Sync

- OTN carries client timing transparently. SDH/E1 services and packet services need a defined sync plan: SyncE, PTP (IEEE 1588 / G.8275.x) or SDH timing references.
- Confirm which boards support SyncE/PTP and the clock-class behaviour **[confirm in HedEx]**.
- Teleprotection relying on GPS can lose it, so check the holdover requirement.

## 8. What to hand the user at each stage

- **Concept:** platform candidates per node type, from `products.md`, with reasoning.
- **Tender:** the requirement list plus a compliance matrix whose "Huawei reference" column cites HedEx document names. Require the bidder to provide link and OSNR planning output, the protection switch-time spec, and the fgOTN/OSU interop statement.
- **Engineering:** node configuration (subracks, boards from HedEx), wavelength plan, service matrix with protection type per service, DCN and IP plan, sync plan, commissioning and acceptance plan.
