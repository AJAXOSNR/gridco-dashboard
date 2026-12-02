# Using Huawei HedEx

**HedEx** is Huawei's product documentation system. It's available online through Huawei Support, where most technical documents need a Huawei support account and some need contract or partner rights. **HedEx Lite** is the offline viewer for downloaded documentation packages.

- Online entry: https://support.huawei.com/enterprise/en/category/optical-transport-pid-1482605678031 (Optical Transport). Carrier customers use the carrier support site.
- Product pages also link to "Documentation", "Software Download" and "Bulletin" under Technical Support.

This skill was built from Huawei's **public product pages only**. The detailed HedEx manuals weren't readable without an account. To go deeper (exact boards, commands, alarm handling), ask the user to download the relevant HedEx document or HedEx Lite package for their **exact product and version** and upload it, or paste the relevant section.

## Find the right document

1. Search by **product and version**, e.g. "OptiX OSN 9800 V100R0xx", "OptiXtrans E6600", "iMaster NCE-T V100R0xx". Documentation is versioned. Using the wrong version is the most common source of wrong commands and alarm meanings.
2. Pick the document type from the table below.
3. Within it, use the HedEx search for the alarm name, board name or feature name.

| Question the user has | HedEx document type to open |
|---|---|
| What does this product do, capacities, system specs | **Product Description** |
| Which boards exist, ports, optical specs (Tx power, sensitivity, reach), indicators | **Hardware Description** |
| Feature principles: ASON, OSU/fgOTN, protection, ROADM, sync | **Feature Description** |
| How to configure a service, protection group, wavelength, sync | **Configuration Guide** (often per NMS: NCE-T or Web LCT) |
| Commissioning steps, optical power commissioning, acceptance tests | **Commissioning Guide** / Deployment Guide |
| Alarm meaning, cause, impact, handling | **Alarms and Performance Events Reference** |
| Fault-location procedures and cases | **Troubleshooting** |
| Routine checks, preventive maintenance | **Maintenance Guide** |
| Replacing a board, fan, power module | **Parts Replacement** |
| Installation, cabinets, cabling, grounding | **Installation Guide** / Quick Installation Guide |
| CLI syntax | **Command Reference** (where CLI is supported) |
| NCE-T installation, northbound interfaces, user guide | iMaster NCE-T product documentation (separate from NE docs) |
| Upgrade path and procedure | **Upgrade Guide** + release notes for the target version |
| Known issues, fixed defects | **Release Notes** and **Bulletins** |

## Working with uploaded HedEx content

- Treat it as authoritative for that product and version. Cite the document name and section in answers.
- If the uploaded version differs from the NE version in the field, say so.
- Huawei documentation is copyrighted and usually licensed to the customer. Use it to answer the user's questions. Don't republish it verbatim outside the user's organisation.
