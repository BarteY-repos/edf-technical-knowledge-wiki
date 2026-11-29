# Research reconciliation and evidence queue

Updated 29 November 2026. This file is an **editorial reconciliation register**, not a runtime qualification ledger. Do not count an assertion as missing merely because a historical archive contains it: the same observation may be incorporated elsewhere in the wiki under a different name, revised by a later checkpoint, or superseded by actual original-file tests.

## Source authorities inspected

| Source and latest known state | Scope | Integration disposition |
| --- | --- | --- |
| `EDF41_EDF6_FULL_MISSIONPACK_MASTER_PROJECT_BASELINE_V1_2026-11-18.md`, v3.67/R340 (28 Nov) | Original EDF4.1→EDF6 missions, map/collision conversion, Havok NAV, scripted NPC creation and native EDF6 calls; chronological R145–R340 corrections | R145/R146/R169/R172/R239/R277–R306 essentials reconciled in RC7; later original MAPO/HKT face/material/shape-key lineage remains to be cross-checked against specialist pages. The R340 source-only builder's mission output is **not** a public gameplay pass. |
| `EDF_SDK_MASTER_DECISION_BASELINE_V1_2026-11-17.md`, source routing section 118 | Original-source and historical EDF5/EDF6 analysis index, with linked specialized projects | Index for article-level checks; do not automatically paste archives or treat other contributors' code as redistributable. |
| `knowledge_hub_nov25_reconciliation.md` | EDF FULL KNOWLEDGE WIKI crosswalk of 4,491 source facts, 822 crosswalk entries, 1,993 fact IDs incorporated during RC2 | Already materially integrated before RC5; perform **ID-level diffs** against catalog before claiming further omissions. |
| `R6_UNIFIED_KNOWLEDGE_ASSERTION_LEDGER.json` | Older EDF5→EDF6 research evidence ledger with 48,938 records and per-assertion provenance/status | A historic ledger, **not 48,938 missing wiki facts**, and not newer than all original-source experiments. Sample strong original-binary records then check existing article wording and later contradicting evidence. |
| `EDF_COMMUNITY_TECHNICAL_FINDINGS_R73_2026-11-15.html` | Community and native RE summaries | Already covered in various wiki articles; verify individual claims, source permissions and attribution. |
| Blender MDB add-on `1.9.4.0040` shader DAGs plus exact original EDF6 `EDF.dll` | 169 named shader records, AO GPU resources, CPU Dispatch and `t9` combine | RC6 integrates source-extracted DAG pattern in 57/169 and 26 named map variants and exact AO→combine static CPU path; live pixel parity remains untested. |

## Next reconciliation passes

1. **Original EDF6 Havok callback and ownership chain:** R307–R315 and R323–R325 distinguish original body ID, shape key, child triangle key, source MAD owner and runtime hit. Check existing wiki HKT/MAD/MAPO articles and exclude private face/XYZ tables. The present RC7 article stops at actual selected hit-collector/callback semantics; it does not invent an M158 hit.
2. **Original map conversion as a source-only case study:** R145/R186 full original NAV geometry, R195b/R237/R325 exact collision readbacks and R326–R340 offline staging. Before publishing new absolute claims, compare the relevant current map-reconstruction articles; label reconstructed/neutral outputs, original inputs and live runtime separately. No converted mission content or game binaries may be copied into the wiki.
3. **Knowledge Hub and R6 assertion audit:** reconcile unique fact identifiers and source SHA before adding pages. Historical `R6` results can be lower-certainty, duplicated, or contradicted; do not substitute an assertion count for new knowledge.
4. **Other original and third-party archives:** continue article-specific review of community findings, Shader Fidelity, FieldRender, and original SDK handoffs, preserving author credit and redistribution limits. The prior RC4–RC6 corrections are current; do not resurrect claims contradicted by native shader DAG or CPU code.

## Evidence and release boundary

- Public source statements require a precise origin (original retail input vs. add-on extracted graph vs. source-generated output vs. later static game code vs. observed frame/gameplay). Provenance, version/checkpoint and scope travel with each promoted claim.
- Original EDF6 `EDF.dll` used for RC6/RC7 static code checks has SHA-256 `0d5092393a1b9d8f1b75b0c93d8a8f65615a36a92c46e40349c2b66c733d0916`. The local retail binaries and private EDF4.1 MAC/MAD/mission data are research inputs only, not repository payloads.
- The latest inspected original project baseline R340 is explicitly **source-only**: 21 original EDF4.1 missions × OFFLINE/ONLINE inputs across four maps are a builder target, not 21 observed EDF6 Windows gameplays. The MissionBundle/navigation runtime acceptance gates remain open. No installable or live NPC/online qualification is asserted by RC7.
- Reproducible public tests for this site are `python3 tools/check_static_site.py`, `node --check assets/site.js`, the RC6 shader DAG checker (on a separately supplied external add-on archive) and `sha256sum -c SHA256SUMS.txt` after regeneration. A green static site does **not** validate original Havok runtime.
