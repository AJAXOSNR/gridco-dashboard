# Kintampo → Adubiliyili 400G DWDM over OPGW — Concept Design (Huawei)

**Stage:** Concept / feasibility (order-of-magnitude). **Prepared:** 2026-12-02 with the `tse` and `huawei-optical` skills.
**Status of figures:**
- [public page] = Huawei public product page (see `.claude/skills/huawei-optical/references/products.md`)
- [illustrative] = typical industry value, to be replaced by measured or vendor data
- [confirm with Huawei] = needs Huawei planning-tool output or HedEx data

---

## 1. Summary

- **Route:** GRIDCo Kintampo substation → Adubiliyili substation (near Tamale), about **210 km** of OPGW, with **no intermediate point of presence**.
- **Requirement:** 400 Gb/s capacity on Huawei DWDM.
- **The problem:** a single 210 km OPGW span has an estimated **end-of-life loss of about 49–55 dB** (≈52 dB design case). That is beyond a normal booster plus pre-amplifier link. At that loss:
  - Booster + pre-amp only gives about **4–7 dB OSNR**. Nothing works.
  - Adding **Raman** gives about **10–13 dB**. That's still short of 100G QPSK with margin.
  - Adding **Raman + ROPA** (remote optically pumped amplifier) gives about **20–23 dB**. That closes for **100G and 200G QPSK** wavelengths, but not for a native 400G wavelength.
- **Recommendation:**
  1. **First choice: Option A.** Find an in-line amplifier (ILA) location roughly mid-route. That could be a GRIDCo substation, switching station or a powered tower-base shelter. It needs no traffic, just power and space. It turns the link into **two ~26–28 dB spans with about 24–27 dB OSNR**. Native 400G wavelengths and 96-channel growth are then straightforward.
  2. **If no mid-route site is possible: Option B.** An unrepeatered single span with high-power booster + Raman + ROPA. Carry the 400G capacity as **2 × 200G QPSK** (or 4 × 100G QPSK) wavelengths, not 1 × 400G. Huawei's planning tool must prove at least 3 dB end-of-life OSNR margin.
- **Platform:** Huawei **OptiXtrans E6600 (E6616)** at both ends. Use OSN 9800 or E9600 instead if this link will join the national backbone. The single most important item to confirm with Huawei: **does the chosen platform support the Raman/ROPA unrepeatered configuration?**

---

## 2. Inputs and assumptions (confirm each)

| Item | Assumed | Action |
|---|---|---|
| Route length | 210 km (given) | Confirm from the line schedule |
| Fibre length | 214–218 km (route + 2–4 % for sag, droop at towers, slack loops, down-leads, approach cables) | **Measure with OTDR** |
| Fibre type | ITU-T G.652.D single-mode in OPGW | Confirm from OPGW datasheet and test records |
| Attenuation at 1550 nm (cabled) | 0.20–0.22 dB/km [illustrative] | Measure end to end at 1550 and 1625 nm |
| OPGW joint (splice) spacing | about 4.5 km (drum length), ≈48–49 joints | From as-built records |
| Splice loss | 0.05 dB average [illustrative] | From splice records / OTDR |
| Fibres available | ≥2 dark fibres for DWDM | Confirm OPGW fibre count and allocation |
| Traffic | 400 Gb/s aggregate (Ethernet assumed), plus GRIDCo operational services? | **Confirm the service list** (section 7) |
| Growth | Unknown | Confirm the 5- and 10-year capacity target |
| Power at stations | -48 V DC substation battery systems | Confirm spare capacity and autonomy |

---

## 3. End-of-life link budget (single span)

| Element | 214 km @ 0.20 | 218 km @ 0.20 | 214 km @ 0.22 | 218 km @ 0.22 |
|---|---|---|---|---|
| Fibre | 42.8 dB | 43.7 dB | 47.1 dB | 48.0 dB |
| OPGW joints (48–49 × 0.05) | 2.4 | 2.5 | 2.4 | 2.5 |
| Terminations (ODF connectors + approach-cable splices, both ends) | 2.0 | 2.0 | 2.0 | 2.0 |
| Repair allowance (lightning/storm repairs over life) | 1.0 | 1.0 | 1.0 | 1.0 |
| Ageing / temperature | 1.0 | 1.0 | 1.0 | 1.0 |
| **End-of-life span loss** | **49.2** | **50.1** | **53.5** | **54.5** |
| + operating margin 3 dB | 52.2 | 53.1 | 56.5 | 57.5 |

**Design case: about 52 dB.** Every 0.01 dB/km of attenuation is worth about 2 dB on this span, so **measured attenuation decides the design**. Section 6 lists the measurements needed.

Method: `tse` → transmission → `fundamentals/03-optical-link-budget-dispersion.md`.

---

## 4. OSNR feasibility

Simplified single-span estimate: OSNR(0.1 nm) ≈ 58 + P_ch − NF_eq − L. For the ROPA case, it adds a typical improvement of about 10 dB. [illustrative]

| Amplification | L = 49 dB | L = 52 dB | L = 55 dB |
|---|---|---|---|
| Booster + pre-amp (NF ≈ 5.5 dB), +3 / +6 dBm per channel | 6.5 / 9.5 | 3.5 / 6.5 | 0.5 / 3.5 |
| + backward Raman (NF_eq ≈ −1 dB) | 13.0 / 16.0 | 10.0 / 13.0 | 7.0 / 10.0 |
| + Raman + ROPA | 23.0 / 26.0 | **20.0 / 23.0** | 17.0 / 20.0 |
| **Option A**: ILA, 2 × 26–28 dB spans, +3 dBm/ch | 24.5–26.5 (any case) | | |

**Required OSNR** (back-to-back, at soft-decision FEC threshold) **+ 3 dB system margin** [illustrative; confirm per Huawei module]:

| Line format (per wavelength) | Required | With margin | Option B (≈20–23 dB) | Option A (≈24–27 dB) |
|---|---|---|---|---|
| 100G DP-QPSK | ~12 dB | ~15 dB | ✅ comfortable | ✅ |
| 200G DP-QPSK (~64–70 GBd) | ~15–16 dB | ~19 dB | ✅ (tight at L = 55) | ✅ |
| 200G DP-16QAM | ~19–20 dB | ~23 dB | ⚠️ marginal | ✅ |
| 400G high-baud QPSK/PCS (~130 GBd) | ~17–19 dB | ~21 dB | ⚠️ marginal | ✅ |
| 400G DP-16QAM (~64 GBd) | ~23–24 dB | ~27 dB | ❌ | ⚠️ / ✅ depending on margin |

**Conclusion:**
- A single span **without ROPA does not meet 400G aggregate at end of life**.
- With Raman + ROPA, **2 × 200G QPSK** is the robust way to deliver 400 Gb/s.
- An ILA site makes native 400G wavelengths possible and gives room to grow.

---

## 5. Options

### Option A — In-line amplifier site (recommended if any site is feasible)
- **Topology:** Kintampo terminal — ILA (≈ mid-route, ±20 km is fine) — Adubiliyili terminal.
- **Optics:** standard booster and pre-amplifier EDFAs; no Raman or ROPA.
- **Wavelengths:**
  - Day 1: 1 × 400G, or 2 × 200G for line-card redundancy
  - Growth: up to the platform's channel count (E6600: up to 96 λ, 400G/λ, 19.2T/fibre [public page])
- **Site needs:**
  - A small cabinet, -48 V DC with battery backup, cooling or ventilation, security, and access to an OPGW joint box for the cut-in
  - A GRIDCo substation or switching station near mid-route is ideal. The site is not a traffic POP: it only amplifies.
- **Pros:** much more margin; native 400G; simple, standard spares; easy growth; ordinary laser-safety levels.
- **Cons:** a powered site to build and maintain. If no substation exists mid-route, it needs solar + battery with security.

### Option B — Unrepeatered single span (if no mid-route site)
- **Optics:**
  - High-power booster at each transmitter
  - Backward (and possibly forward) **Raman** pumping at each receiver
  - **ROPA** modules spliced into the OPGW at a joint box about **60–100 km before each receiver** (one per direction). The exact positions come from Huawei's planning tool.
  - All of this is [confirm with Huawei]: availability on the chosen platform, pump powers, ROPA position, achievable OSNR.
- **Wavelengths:**
  - Day 1: **2 × 200G DP-QPSK** (or 4 × 100G DP-QPSK) = 400 Gb/s
  - **Growth is limited**: total booster power is shared, so more channels means less power per channel and lower OSNR. Ask Huawei for the channel-count vs OSNR curve.
- **OPGW constraints:**
  - The ROPA sits in a **tower joint box**. It needs a box rated for it and possibly an outage or live-line procedure to install and maintain.
  - Raman needs a very clean first 20–30 km from each end: low point losses, high return loss, fusion-spliced pigtails, no extra connectors.
  - Pump powers are high. Treat the ODF and the first joint boxes as **high-power laser hazard areas**.
- **Management:** the optical supervisory channel (OSC) may not close over a ~52 dB span. Plan in-band management (OTN GCC overhead) or out-of-band DCN over GRIDCo's existing network. [confirm with Huawei]
- **Pros:** no intermediate site.
- **Cons:** expensive specialist optics; tight margin; growth-limited; complex commissioning; a fibre repair near the ends or near a ROPA can collapse the margin.

### Option C — Lower capacity per wavelength, more fibres
- Only if Option B's margin fails at measured values: use two fibre pairs, each carrying 2 × 100G QPSK. It still needs Raman (+ROPA) and uses more OPGW fibres. It's a fallback, not a target.

---

## 6. Pre-design fibre characterisation (do this first)

For every candidate fibre (test at least 4 to choose the best pair):

1. **Bidirectional OTDR** at 1550 nm and 1625 nm from both ends, with a high-dynamic-range OTDR and launch/receive leads. 210 km exceeds most OTDRs from one end, so stitch the two directions. Record:
   - The location and loss of every joint
   - Any point loss above 0.15 dB
   - Bends at down-leads
   - Total fibre length (this replaces the 214–218 km assumption)
2. **End-to-end insertion loss** with a stable source and power meter at 1550 and 1625 nm, in both directions.
3. **Optical return loss** at each end (critical for Raman).
4. **PMD and chromatic dispersion** end to end. Coherent optics tolerate CD, but record it, and check PMD on older OPGW.
5. **Ends:** inspect and clean the ODFs and approach cables. Replace any connectorised joints inside the first few km with fusion splices if Option B is chosen.
6. **ROPA tower candidates (Option B):** identify the joint-box towers about 60–100 km from each end. Record their access, outage requirements and box condition.

**Decision gate:** if the measured end-of-life loss is ≤ 50 dB and Huawei's planning tool shows ≥ 3 dB margin for 2 × 200G QPSK, Option B is viable. Otherwise, pursue Option A.

---

## 7. Services and protection (confirm with GRIDCo operations)

- **Traffic mapping on Huawei MS-OTN** [public page: E6600 supports PCM/PDH/SDH/PKT/OTN, fgOTN]:
  - Bulk Ethernet (corporate/IT, inter-site data): 100GE or 10GE clients into ODU4/ODUflex
  - Operational services (SCADA/RTU, teleprotection, PMU, dispatch voice): E1/C37.94/Ethernet into **VC-12 or fgOTN hard pipes**. Not packet.
- **Latency:** about **1.07 ms one way** in fibre (218 km × 4.9 µs/km) plus equipment. That's fine for teleprotection, but current-differential schemes need **symmetric** paths. Keep both directions on the same fibre pair and protection state.
- **Protection:**
  - Both fibres are in the **same OPGW**, so a cable failure (e.g. a tower collapse) takes out both. Fibre-pair protection within this cable only covers fibre-level faults.
  - Real protection needs a **physically diverse path**: another GRIDCo fibre route between the two areas, a ring through other substations, or microwave/leased capacity for the critical services.
  - Use ODUk SNCP for critical services across the diverse path. See `tse` transmission rule 1 and `fundamentals/07`.
- **ASON:** don't put teleprotection under control-plane restoration. Use fixed 1+1 with known switch time.

---

## 8. Huawei platform selection

| Candidate | Why | Watch-outs |
|---|---|---|
| **OptiXtrans E6600 (E6616)** — recommended | Positioned for energy; PCM/PDH/SDH/PKT/OTN in one box; fgOTN; up to 400G/λ; 96 λ DWDM; 19.2T/fibre; 14 service slots (DC); 110–220 V AC or -48/-60 V DC [public page] | **Confirm support for high-power booster, Raman and ROPA** (Option B) [confirm in HedEx: Hardware Description; Huawei solution team] |
| **OptiX OSN 9800 M12** or **OptiXtrans E9612** | Use if the link becomes part of a national 400G–800G backbone; C+L capable; up to 800G–1.2T/λ [public page] | Larger and costlier for a two-node link |
| OptiX OSN 1800 V | Compact; up to 200G/λ, 80 λ [public page] | Could carry 2 × 200G, but limited headroom and growth. Confirm Raman support. |

**Ask Huawei to provide, at the next stage:**
1. Planning-tool output (span design, ROPA positions, per-channel OSNR at beginning and end of life, margin) for **Option A and Option B** on the measured fibre data
2. The board list: transponders/line cards, boosters, Raman, ROPA, mux/demux, OSC/DCN approach [confirm in HedEx]
3. Required OSNR per selected module, and Raman/ROPA pump powers with the laser-safety classification
4. Power consumption per node (for substation DC sizing) and the cabinet layout
5. iMaster NCE-T integration and DCN design
6. The fgOTN/OSU and C37.94/E1 interface boards for GRIDCo operational services

---

## 9. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Measured attenuation is higher than assumed (+0.01 dB/km ≈ +2 dB) | Option B fails | Measure first (section 6); keep Option A open |
| Single OPGW, no diversity | One event drops all services | Diverse route for critical services |
| Lightning or storm damage to OPGW | Repair splices eat margin; long repair time | Repair allowance in the budget; spare OPGW and joint kits; ROPA tower access plan |
| ROPA in a tower joint box | Hard to reach; may need a line outage | Choose accessible towers; GRIDCo outage planning; spare ROPA |
| High Raman pump power | Laser hazard; connector burn | Keep ALS on; fusion splices; high-power connector practice; access control at the ODF |
| OSC not closing over the span | Loss of NE management | In-band GCC or out-of-band DCN |
| Growth beyond 400G under Option B | Re-engineering | Prefer Option A for growth |
| Vendor-restriction policy | Procurement blocked | Check before writing a Huawei-specific spec (`huawei-optical` rule 6) |

---

## 10. Next steps

1. Confirm the inputs in section 2, especially **the service list and growth target**.
2. **Characterise the OPGW fibres** (section 6) and update the budget with measured values.
3. **Survey for a mid-route ILA site** (substation, switching station or tower-base shelter with power).
4. Send the measured data to Huawei and get planning-tool results for Options A and B.
5. Pick the option at a decision gate. Then move to the tender stage: specification, compliance matrix, BOQ. The `tse` and `huawei-optical` skills can draft those.

## HedEx documents to open (once the platform and version are chosen)
- **Product Description:** system specs and supported DWDM configurations
- **Hardware Description:** optical amplifier, Raman and ROPA boards (if supported); transponder optical specs (Tx power, required OSNR, CD/PMD tolerance)
- **Feature Description:** optical power management (ALS, AGC, APE, IPA), protection, fgOTN
- **Commissioning Guide:** optical power commissioning for long single spans
- **Alarms and Performance Events Reference:** for the O&M handover
