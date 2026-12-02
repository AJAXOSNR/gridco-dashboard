# Troubleshooting Huawei OTN/WDM — Layered Method

The method is standards-based: ITU-T G.709 / G.798 defects and the OTN layer stack. Huawei's alarm display names, severities and handling steps are defined in the HedEx **Alarms and Performance Events Reference** for each NE and software version. Always look the exact alarm up there before acting.

## 0. Before diagnosing, collect

1. The **current alarm list**, with NE, subrack/slot/board/port, alarm name, severity and first-occurrence time. Also the history for the same ports over the last 24 hours to 7 days.
2. **Optical power:** current input/output power on the affected ports, and the 15-min/24-h performance history.
3. **Recent changes:** maintenance, wavelength adds, fibre work, power events, software upgrades.
4. **Topology:** is the alarm on one NE, one span, one wavelength, or one service?
5. **Protection state:** has a protection switch happened? Is the service now on its protection path?

## 1. Find the layer, work upstream

Alarms propagate downstream as AIS/BDI-type signals. The **root cause is the alarm at the lowest layer and furthest upstream**. Work from the bottom:

| Layer | What it means | Standard defects (G.798 style) | Typical root causes |
|---|---|---|---|
| Fibre / OTS | Light on the span | LOS, input power low/high, OSC failure | Fibre cut, dirty or damaged connector, bend, OPGW/ADSS splice fault, amplifier fault, wrong attenuator |
| OMS / OCh | Multiplexed band / one wavelength | Channel power low, missing channel, power tilt | WSS/ROADM fault, mux/demux port, wavelength misconfiguration, power equalisation not converged |
| OTU | Line frame | LOF, LOM, FEC degradation, BDI | Low OSNR, dispersion beyond tolerance, transponder fault, wrong FEC mode at the two ends |
| ODU | Path | AIS, OCI, LCK, BDI, TIM, DEG, SSF | Upstream failure (follow AIS back), cross-connect missing, trace mismatch (wrong fibre or port), maintenance lock left on |
| Client | Service | Client LOS/LOF, Ethernet link down, SDH B1/B2/B3 errors | Client optic, patch cord, rate/mode mismatch, far-end equipment |

**Huawei naming style:** examples you'll commonly see are `R_LOS`, `R_LOF`, `IN_PWR_LOW`, `IN_PWR_HIGH`, `OUT_PWR_LOW`, `MUT_LOS`, `BEFFEC_EXC`, `OTU_LOF`, `ODU_PM_BDI`, and SDH-era `MS_AIS`, `AU_AIS`, `B1_EXC`, `B2_EXC`, `B3_EXC`. These show the pattern, but they aren't an authoritative list. Names vary by board type, layer index (e.g. OTU2/OTU4) and version. **Confirm each in the Alarms and Performance Events Reference.**

## 2. Decision checks by symptom

**LOS / input power low on a line port**
1. Check the upstream NE's output power on the same span. Is it transmitting normally?
   - If **yes**, the fault is the span. Compare current span loss with the commissioning baseline. Shoot an OTDR from the nearer end to locate it, and give the fault distance to the OSP team (OPGW tower or ADSS pole number from GIS).
   - If **no**, it's an upstream amplifier or board fault, or ALS shutdown triggered by the reverse direction. Check the reverse direction too, because ALS links both directions.
2. A sudden loss increase of a few dB with no LOS usually means a connector or patch-cord problem, or a macrobend at an ODF or splice tray. Clean and inspect before replacing anything.

**FEC pre-correction BER rising / FEC-exceeded alarm, no LOS**
- The OSNR or dispersion margin is eroding. Look at:
  - Span-loss creep
  - Amplifier gain at its limit
  - Channel power tilt after adds or drops
  - Polarisation effects on old fibre
- Trend it in NCE-T performance data. The fibre-health prediction feature helps here.

**ODU AIS / SSF on a service, everything else clean locally**
- Follow the path upstream on NCE-T until you reach the NE where the defect *originates*. AIS is a symptom, not a cause.

**TIM (trail trace mismatch)**
- Almost always a misconnection: a wrong patch at an ODF, or a swapped fibre during maintenance. Compare expected and received trace, then fix the patching, not the trace setting.

**Protection switched and not reverting**
- Check the revertive/non-revertive mode and wait-to-restore timer, and whether the working path is truly clear (look for DEG/BER on it).
- Manual switch commands are service-affecting. They need a MOP.

**Intermittent errors on SDH/E1 teleprotection or SCADA**
- Check the sync status first: slips point to timing, not optics.
- Then check for path changes, because ASON reroutes alter latency and asymmetry.
- Then check B1/B2/B3 counters per section, line and path to localise the fault.

## 3. Performance monitoring baseline

At commissioning, and after every change, record per span and channel:
- Input/output power
- Amplifier gain
- OSNR (from the board where available, or an OSA)
- Pre-FEC BER
- Span loss

Keep it in the network records. Most "mystery" faults are found by comparing against this baseline.

## 4. Safety and change control

- **Fibre work:** treat every amplified port as hazardous. Confirm ALS is active and the far end is shut down before disconnecting.
- Any loopback, laser shutdown, forced switch, cross-connect change or board reset is **service-affecting**. It needs a MOP, a backup, an approved window and a rollback.
- **Board replacement:** follow the HedEx "Parts Replacement" procedure for that board: ESD protection, hot-swap rules, and any configuration auto-restore behaviour.

## 5. Where in HedEx

| Need | Document type |
|---|---|
| Meaning, impact and handling of a specific alarm | Alarms and Performance Events Reference |
| Fault-location flowcharts, typical cases | Troubleshooting guide |
| Routine checks and preventive maintenance | Maintenance Guide / Routine Maintenance |
| Board swap steps | Parts Replacement |
| Optical power specs per board | Hardware Description |
