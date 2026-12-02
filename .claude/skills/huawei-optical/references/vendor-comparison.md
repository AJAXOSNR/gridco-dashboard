# Huawei vs ZTE Optical Transport — Comparison and Tender Evaluation

Shared by the `huawei-optical` and `zte-optical` skills. Figures are from each vendor's public product pages (retrieved 2026-12-02). See `huawei-optical/references/products.md` and `zte-optical/references/products.md` for full detail and URLs. Public marketing figures are maximums, not what a given configuration delivers, so evaluate bids on the configured BOQ and planning output.

## Platform mapping by network role

| Role | Huawei (public pages) | ZTE (public pages) |
|---|---|---|
| Access / substation / small aggregation, box type | OptiX OSN 1800 (I Enh, II, II Enh, V); OptiXtrans E6608/E6616 | ZXMP M721 (CX61A(E), CX63A(E)/DX63(E), CX66A(E)) |
| Production-network converged transport (heavy E1/SDH) | OptiXtrans E9624X (384 E1/subrack; 480G VC4 + 40G VC3/VC12) | ZXMP M721 (E1 + SDH clients, ODUk/PKT/VC/fgOTN/OSU cross-connect). Confirm E1 density with ZTE. |
| Regional / backbone core | OptiXtrans E9600 (E9605/E9612/E9624); OptiX OSN 9800 (M12/M24/U32 Enh) | ZXONE 9700 (S/G2K/S3K/S6K electrical, NX41/DX41/NXG transmission, OX42 OXC subracks) |
| Data-centre interconnect | OptiXtrans DC908 Pro; OptiX OSN 9800 K12/K36 | ZXONE 7000 |
| Management / control | iMaster NCE-T | ZTE transport management/control platform. Confirm the product name and version with ZTE (see `zte-optical`). |

## Headline public figures

| Item | Huawei | ZTE |
|---|---|---|
| Small-box max per-λ | OSN 1800: 100G/200G; E6600: 400G | M721: 10G/100G/200G/400G |
| Small-box cross-connect | OSN 1800 V: 700G ODUk; E6600: 2.8T/chassis | M721: up to 2.8T/subrack, 200G per slot |
| Small-box DWDM channels | OSN 1800: 80; E6600: 96 | M721: 40/48/80/96 |
| Small-granularity hard pipes | fgOTN (E6600/E9600/E9624X, "G.709.20"); OSUflex (OSN 9800) | fgOTN and OSU in M721 unified cross-connect; ODUk/PKT/VC/fgOTN in HI-OTN solution |
| Core cross-connect | OSN 9800: 64T, scalable to 100T; 9800 K36 up to 57.6T ODUk | ZXONE 9700: up to 64T per subrack, 1.6T per slot |
| Optical switching | ROADM; E9600 "optical + electrical grooming" | ROADM on M721 (2–9 degrees, CDC/flex grid); OXC on ZXONE 9700 (16/32 degrees, upgradable to 40+) |
| Max per-λ, core | 800G (OSN 9800, expandable to 1T/2T); 1.2T (E9600, 9800 K) | Line side up to OTUC16 on ZXONE 9700; 800G/1.6T C+L modules (solution pages) |
| Spectrum | Super C + super L (120 λ @ 50 GHz each); E9600 C 6 THz + L 6 THz, 96T/fibre | C+L full band, 12 THz, "single-fibre 100T" (solution pages) |
| DCI box | DC908 Pro: 2U, 12.8T, 100–800G line | ZXONE 7000: 2U, 12.8T, up to 800G, evolvable to 1.6T |
| Power options | -48/-60 V DC; 110/220 V AC; 240/336 V HVDC (model dependent) | -48 V DC; 110/220 V AC; 240 V HVDC |
| Extended temperature, small box | Not stated on page | M721 CX61A(E): -25 to 65 °C |
| Security claims | AES-256 encryption (DC908) | Quantum encryption capability (ZXONE 9700); EUCC Substantial certification of OTN portfolio (ZTE news) |

## Utility-specific evaluation criteria (vendor-neutral)

Score each bid on evidence, not brochure claims:

1. **Legacy TDM:** E1/C37.94/G.703 density per node, SDH VC-12 grooming, and a migration path to fgOTN/OSU without a forklift.
2. **Teleprotection fitness:**
   - Guaranteed one-way latency and asymmetry per path, with test results
   - Protection switch time per mechanism
   - Behaviour under control-plane (ASON) restoration
3. **Optical design proof:**
   - Vendor planning-tool output for the actual route: span losses, OSNR margin at end-of-life, number of amplifier and ROADM sites
   - Power and space needs at substations
4. **Availability:** equipment redundancy (control, power, fans, cross-connect), and protection options per service class.
5. **Sync:** SyncE/PTP support and profiles, holdover performance, SDH timing.
6. **Management:**
   - NMS scale, redundancy (geo-HA), northbound interfaces (SNMP/NETCONF/RESTCONF/TAPI)
   - Integration with the utility's umbrella NMS and SOC, role-based access, audit logs
7. **Cybersecurity:** IEC 62443 alignment, encryption options, hardening guide, patch policy, product security certification. Plus any **government or utility vendor-restriction policy**: check this first, it can disqualify a vendor outright.
8. **Environment:** DC/AC/HVDC options, temperature range for unconditioned substation rooms, ETSI/19-inch fit.
9. **Lifecycle:** release roadmap, end-of-sale/end-of-support commitments, spares strategy, local support presence, training.
10. **Documentation access:** which manuals the utility gets (HedEx or ZTE equivalent), offline packages, language.

## Interworking

- Huawei and ZTE OTN don't share a management system or control plane. At OTU/ODU level, interworking is limited to standard G.709 client and line handoffs. Proprietary FEC, OSU/fgOTN implementations and ASON don't interwork.
- **Practical pattern:** keep each vendor in its own domain, interconnect at standard client interfaces (10GE/100GE, STM-n, OTU2/OTU4 grey) at defined gateway sites, and manage end to end through an umbrella NMS or TAPI-based orchestration.
- **Alien wavelengths** (one vendor's transponder over the other's line system) are possible in principle. They need joint planning and both vendors' agreement, so treat them as a project risk.
