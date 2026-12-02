# ZTE Optical Transport — Product Facts (public pages)

**Sources:** ZTE global website product and solution pages, and the public "Technical White Paper on Single-Wavelength 400G LH Optical Transport" (ZTE, V1.0, 2023-10-31), retrieved 2026-12-02. Figures are quoted as published. Anything else must be confirmed in ZTE documentation or with ZTE.

- Optical network solutions: https://www.zte.com.cn/global/solutions_latest/optical_network_en.html
- Product index: https://www.zte.com.cn/global/product_index.html

## Portfolio at a glance

| Product | Positioning (ZTE's words, condensed) | Typical fit for a power utility |
|---|---|---|
| **ZXMP M721** | Compact OTN for the MAN aggregation/access layer; integrates OTN, WDM, TDM and IPRAN/PTN | Substation, regional aggregation and access nodes; mixed E1/SDH + Ethernet |
| **ZXONE 9700** | Ultra-large-capacity OTN for core backbone and metro; full band; OXC | National/regional backbone core and major hubs |
| **ZXONE 7000** | Box-type beyond-100G OTN for data-centre interconnect | DC/DR site interconnect |
| **ZENIC ONE (R10, R22)** | Listed under "Management and Control" on ZTE's product index | Network management/control. Confirm with ZTE which release manages ZXONE/ZXMP in a given network. |

Note: ZTE has marketed other optical products in the past (e.g. ZXONE 19700 and earlier ZXMP/ZXWM lines). They aren't on the current public optical product pages, so confirm their status with ZTE before citing specs.

## ZXMP M721
URL: https://www.zte.com.cn/content/zte-site/www-zte-com-cn/global/product_index/optical-network-en/Item02-en/zxmp-m721/zxmp-m721.html

- Unified cross-connect of **ODUk / PKT / VC / fgOTN / OSU**; 2M – 100G service access; fixed-line, wireless and private-line services.
- **40/48/80/96-wavelength DWDM**; 10G/100G/200G/400G per wavelength.
- Up to **2.8T cross-connect per subrack**; up to **200G backplane per slot**.
- Optical layer: **2–9 degree** grooming; ROADM options colored/colorless, directional/directionless, flex grid.
- O&M: **OTDR, APO** (automatic power optimisation) and optical performance monitoring.
- Equipment-level and network-level protection.
- Clock synchronisation and **1588v2 time synchronisation** (meets 4G/5G precision requirements).

| Subrack | Dimensions (H×W×D) | Operating temperature |
|---|---|---|
| CX61A(E) | 55 × 446 × 240 mm | **-25 to 65 °C** |
| CX63A(E) / DX63(E) | 130.5 × 442 × 240 mm | -5 to 50 °C |
| CX66A(E) | 264 × 442 × 240 mm | -5 to 50 °C |

- Client side: E1, STM-1/4/16/64, FE/GE/10GE/40GE/50GE/100GE/400GE, FC100–FC3200, OTU1/OTU2/OTU2e/OTU4.
- Line side: OTU1/OTU2/OTU2e/OTU4/OTUC2/OTUC4.
- Power: -48 V DC; 110/220 V AC; 240 V HVDC. Humidity 5–85 %.

## ZXONE 9700
URL: https://www.zte.com.cn/content/zte-site/www-zte-com-cn/global/product_index/optical-network-en/item01-en/zxine-9700-en/zxine-9700-en.html

- Core backbone and metro; rates 10G/100G/200G/400G/600G/800G/1.6T.
- Unified cross-connect of ODUk / Packet / VC / fgOTN / OSU.
- **C6 + L6 THz** full spectrum, "single-fiber 100T".
- **1.6T backplane per slot; up to 64T cross-connect per subrack.**
- **OXC** on an optical backplane: 16/32 degrees, architecture upgradable to 40+.
- Intelligent fan control; boards, ports and buses can sleep on demand.
- O&M: precise planning, fast provisioning, global visibility, automatic diagnosis.
- Device- and network-level protection; **quantum encryption capability**.

Subracks (H×W×D, mm):
- Electrical cross-connect: S1 530.6×533×286.8 · S2 1108.4×533×286.8 · S3 1822×533×314.6 · S6 1822×533×639 · G2K 886.2×533×290 · G2K-E 755.6×533×295 · S3K 1972×533×295 · S3K-E 1972×533×294.8 · S3K(G) 2200×600×600 · S6K 2200×600×600 · S3K-E(B) 1972×533×294.8
- Transmission: NX41/DX41 (21-inch) 447×535×275 · NX41/DX41 (19-inch) 447×482.6×275 · NXG1 347×443×295 · NXG0 176.3×442×255.8
- Optical cross-connect: OX42 1400×533×310.4 · OX42-E 1397×533×304 · OX42-S 842×533×304

- Client side: STM-1/4/16/64, FE/GE/10GE/100GE/200GE/400GE, FC100–FC3200, OTU1/OTU2/OTU2e/OTU4.
- Line side: OTU2/OTU2e/OTU4/OTUC2/OTUC4/OTUC8/OTUC16.
- Power: -48 V DC; 110/220 V AC; 240 V HVDC.
- Temperature: NXG1 -5 to +45 °C; NXG0 -5 to +50 °C; other subracks 0 to +45 °C. Humidity 5–85 %.

## ZXONE 7000 (DCI)
URL: https://www.zte.com.cn/content/zte-site/www-zte-com-cn/global/product_index/optical-network-en/ZXONE_7000/ZXONE_7000/ZXONE_7000.html

- 2U box; **12.8T per subrack**; up to 800G per wave, evolvable to 1.6T; line rate 100G–800G adjustable (metro and long-distance DCI).
- Optical and service systems decoupled ("open decoupling"); integrates into the user's management/control system.
- Telemetry and LLDP; lightweight WebGUI; **SNMP** alarms and performance to third-party OSS.
- 88.1 × 442 × 460 mm. Client: 10GE/100GE/400GE, STM-64, FC400–FC3200, OTU2/OTU4. Line: OTU4/OTUC2/OTUC4/OTUC8.
- Power: -48 V DC; 110/220 V AC; 240 V HVDC. 0–40 °C; 5–85 % RH.

## Solution-level claims (ZTE solution pages)

- **"HI-OTN"** (intelligent e-OTN solution): 800G/1.6T full-band C+L integrated optical modules; OXC + electrical cross-connect hybrid; unified ODUk/PKT/VC/fgOTN cross-connection; "AI optical holography, AI optical routing, AI optical optimisation" for O&M.
  https://www.zte.com.cn/global/solutions_latest/optical_network_en/intelligent_e_otn_solution_en.html
- **Full-band OTN:** C+L integration with **12 THz** spectral width, "single-fibre 100T", +25 % system capacity; fewer optical-layer boards and spare types.
  https://www.zte.com.cn/global/solutions_latest/optical_network_en/beyond_100g_solution_en.html
- ZTE news: OTN portfolio certified to **EUCC Substantial** level; C+L 1.6T live-network trials (Türk Telekom).

## Technical points from the 400G LH white paper (paraphrased)

- **Coherent generations:**
  - About 64 GBd supports DP-16QAM metro.
  - About 90 GBd supports PS-16QAM.
  - About 130 GBd supports DP-QPSK ultra-long-haul trunks.
- **400G QPSK** needs about 12 THz (extended C + L) for an 80-wavelength system. 200G QPSK needs about 6 THz (extended C). 100G QPSK fits in about 4 THz of C band.
- Higher-order formats (8QAM → 16QAM → 64QAM) raise the OSNR requirement and shorten reach. Probabilistic or geometric shaping recovers roughly 1–2 dB.
- The back-to-back OSNR tolerance of 400G QPSK is stated as at least 1 dB better than the alternatives compared.
- **C+L challenges:**
  - Stimulated Raman scattering (SRS) moves power from C to L.
  - This needs dummy-light filling and the **APO** algorithm, which works at OMS level:
    - balances inter-band power via C/L amplifier gain
    - corrects in-band slope via amplifier tilt and channel power
    - trims residual ripple via WSS attenuation
  - The paper reports post-APO flatness of about 1.5 dB (C) and 0.5 dB (L).
- **Module mapping (indicative):**
  - 400G 16QAM for medium/short-haul.
  - 200G QPSK / 400G QPSK and PS16QAM for long-haul backbone.
  - 800G PS16QAM/16QAM for metro and DCI.
- **Source:** https://www.zte.com.cn/content/dam/zte-site/res-www-zte-com-cn/mediares/zte/bn-files/Technical%20White%20Paper%20on%20Single-Wavelength%20400G%20LH%20Optical%20Transport_20231103_EN%20.pdf
- The paper is marked "ZTE Confidential & Proprietary" but is published on ZTE's public site. Use it for concepts and cite it. Don't redistribute it.
