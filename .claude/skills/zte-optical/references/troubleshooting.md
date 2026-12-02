# Troubleshooting ZTE OTN/WDM — ZTE-specific notes

Use the vendor-neutral layered method in `../huawei-optical/references/troubleshooting.md`, sections 0–3:
- **Collect:** alarms, power history, changes, topology, protection state.
- **Work from the lowest, most upstream layer:** fibre/OTS → OMS/OCh → OTU → ODU → client.
- **Use symptom checks:** LOS, FEC degradation, AIS/SSF, TIM, protection not reverting, intermittent TDM errors.
- **Keep a performance baseline.**

Its "Huawei naming style" paragraph doesn't apply to ZTE. ZTE alarm names, codes, severities and handling are defined in ZTE's alarm handling manual for each NE type and software version. **Look up every alarm there before acting.** Don't assume a Huawei alarm name means the same thing on ZTE.

## ZTE platform aids

- **Built-in OTDR (ZXMP M721):** run it from the NMS on the affected span to get the fault distance before sending a crew. Compare with the commissioning trace, and convert the distance to a tower or pole number using GIS and slack-loop records (OPGW/ADSS).
- **APO (automatic power optimisation):** after fibre repair or a wavelength add/drop, power may need re-optimising. If channels show tilt or low OSNR after a repair, check that APO completed. Don't manually re-tune gains unless the ZTE procedure says to.
- **Optical performance monitoring:** use per-channel power and OSNR trends to catch slow degradation (span loss creep, connector contamination) before FEC limits are hit.
- **AI-assisted diagnosis:** ZTE's solution pages claim "automatic diagnosis" and AI fault localisation in its management platform. Treat the output as a lead to verify against the alarms and measurements, not as the root cause.
- **C+L systems (ZXONE 9700):** a fault or power change in one band can shift the other band through SRS. After an L-band event, check C-band channel powers too, and the other way round.

## Change control and safety

Same as the Huawei note:
- MOP, backup (NE and ZENIC ONE), approved window and rollback for any loopback, laser shutdown, forced switch, cross-connect change, board reset or software change.
- ALS stays enabled. Treat amplified ports as hazardous.
- Follow the ZTE board-replacement procedure: ESD, hot-swap rules, configuration restore.

## Where in ZTE documentation

| Need | Document type (names vary by product) |
|---|---|
| Alarm meaning, cause, handling | Alarm handling / alarm and notification reference |
| Fault-location procedures | Troubleshooting / maintenance manual |
| Board optical specs | Hardware description / board manual |
| Routine maintenance | Routine maintenance manual |
| Board replacement | Parts replacement / hardware maintenance |
| NMS operations (OTDR, APO, performance) | ZENIC ONE (or NMS in use) operation guide |
