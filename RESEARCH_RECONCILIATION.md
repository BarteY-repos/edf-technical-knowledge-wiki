# Research reconciliation and evidence queue

Updated 29 November 2026. This file is an **editorial reconciliation register**, not a runtime qualification ledger. Do not count an assertion as missing merely because a historical archive contains it: the same observation may be incorporated elsewhere in the wiki under a different name, revised by a later checkpoint, or superseded by actual original-file tests.

## Source authorities inspected

| Source and latest known state | Scope | Integration disposition |
| --- | --- | --- |
| `EDF41_EDF6_FULL_MISSIONPACK_MASTER_PROJECT_BASELINE_V1_2026-11-18.md`, v3.67/R340 (28 Nov) | Original EDF4.1→EDF6 missions, map/collision conversion, Havok NAV, scripted NPC creation and native EDF6 calls; chronological R145–R340 corrections | R145/R146/R169/R172/R239/R277–R306 essentials reconciled in RC7; later original MAPO/HKT face/material/shape-key lineage remains to be cross-checked against specialist pages. The R340 source-only builder's mission output is **not** a public gameplay pass. |
| `EDF_SDK_MASTER_DECISION_BASELINE_V1_2026-11-17.md`, source routing section 118 | Original-source and historical EDF5/EDF6 analysis index, with linked specialized projects | Index for article-level checks; do not automatically paste archives or treat other contributors' code as redistributable. |
| `knowledge_hub_nov25_reconciliation.md` and the 28 November `megawiki_nov25_changed_removed_crosswalk_review_ledger.json` | EDF FULL KNOWLEDGE WIKI 14→25 November source reconciliation: 4,491 facts, 822 original crosswalk records and later delta audit | The 1,993 **new** fact IDs were incorporated in RC2. A separate changed/removed and crosswalk **semantic** review remains incomplete; see the exact queue below. |
| `R6_UNIFIED_KNOWLEDGE_ASSERTION_LEDGER.json` | Older EDF5→EDF6 research evidence ledger with 48,938 records and per-assertion provenance/status | A historic ledger, **not 48,938 missing wiki facts**, and not newer than all original-source experiments. Sample strong original-binary records then check existing article wording and later contradicting evidence. |
| `EDF_COMMUNITY_TECHNICAL_FINDINGS_R73_2026-11-15.html` | Community and native RE summaries | Already covered in various wiki articles; verify individual claims, source permissions and attribution. |
| Blender MDB add-on `1.9.4.0040` shader DAGs plus exact original EDF6 `EDF.dll` | 169 named shader records, AO GPU resources, CPU Dispatch and `t9` combine | RC6 integrates source-extracted DAG pattern in 57/169 and 26 named map variants and exact AO→combine static CPU path; live pixel parity remains untested. |

## Knowledge Hub change and crosswalk ledger — what is still unqualified

The 28 November row-level review of the 14→25 November Knowledge Hub source comparison separates new facts already imported from **updates to previously present facts**. Its counting units are source IDs and crosswalk rows, **not additional missing articles or discoveries**:

| Category in the source ledger | Rows | Editorial status / risk |
| --- | ---: | --- |
| Changed existing source fact IDs | **1,313** | **1,175** source/method/section metadata changes, **113** claim-text changes and **25** source-file moves. A naive textual diff of 113 claims shows 104 old strings still present, three new strings and six editorial rewrites, but no blanket assertion that all 104 represent technical errors is justified. |
| Removed fact IDs, still anchored in the wiki | **74** | **16** have a named successor candidate (e.g. `-2/-3/-4`). Determine whether each is withdrawn, replaced, merged or retained as attributed historical evidence before deprecating an anchor. |
| Older crosswalk rows removed from source | **121** | **105** are text-identical relocations; **16** actually changed wording. Removing 121 rows mechanically would discard legitimate moved material. |
| New/relocated crosswalk rows | **794** | **110** source strings already appear in dedicated articles; **55** do not match the dedicated article literally; **629** belong to 24 topics without a dedicated `kh-crosswalk-*` page. Absence of that page is **not evidence** that those comparisons are absent from game-specific articles. |

High-volume comparison topics without a dedicated crosswalk page include: game-state signals (74 rows), building destruction (45), threads (44), decals (43), netcode (42), HUD drawing (37), HUD regions/sprites (34), world-to-screen (33), object identity (32), frame pacing (30), split screen (29), webs/maps (27), pickups (25) and depth precision (24). The other ten topics account for the remaining rows. Reconciliation must search all existing articles for each *meaning*, respect original fact attribution, and avoid treating a moved source line as new engine behavior.

**Integrated in the current follow-up editorial pass:** the original EDF4.1 147-script R166–R178 route/handle census; native EDF6 filter construction/current-body check R276/R301; original `queryAabb` shapeKey and bodyID writeback R312–R314; the 19 November Knowledge Hub three-game `MapObject_Structure`/`CrashModel` comparison and corrected `ModelDebris` identity; and the R337→R340 direct-from-installed-CPK builder boundary. These are selected article-level reconciliations, **not completion of the 1,313/74/794 review queue**.

## Next reconciliation passes

1. **Original EDF6 Havok callback and ownership chain:** the native filter R276/R301 and selected R312–R314 body-ID/shapeKey dataflow have now been integrated. Continue with R315 and R323–R325 exact placed-MAPO owner linkage, active body/filter state and actual first-hit qualifiers. The articles still do not invent an M158 hit.
2. **Original map conversion as a source-only case study:** R145/R186 full original NAV geometry, R195b/R237/R325 exact collision readbacks and R326–R340 offline staging. Before publishing new absolute claims, compare the relevant current map-reconstruction articles; label reconstructed/neutral outputs, original inputs and live runtime separately. No converted mission content or game binaries may be copied into the wiki.
3. **Knowledge Hub claim and crosswalk audit:** qualify the remaining 113 changed claim texts (prioritize substantive corrections), 74 removed anchored IDs and 16 materially changed crosswalk rows; then review the 55 non-exact and 629 page-less rows against existing game-specific prose. The three-game building/destruction correction is a first semantic integration, not a bulk completion. Historical `R6` results can be lower-certainty, duplicated, or contradicted; do not substitute its 48,938 assertions for 48,938 missing facts.
4. **Other original and third-party archives:** continue article-specific review of community findings, Shader Fidelity, FieldRender, and original SDK handoffs, preserving author credit and redistribution limits. The prior RC4–RC6 corrections are current; do not resurrect claims contradicted by native shader DAG or CPU code.

## Evidence and release boundary

- Public source statements require a precise origin (original retail input vs. add-on extracted graph vs. source-generated output vs. later static game code vs. observed frame/gameplay). Provenance, version/checkpoint and scope travel with each promoted claim.
- Original EDF6 `EDF.dll` used for RC6/RC7 static code checks has SHA-256 `0d5092393a1b9d8f1b75b0c93d8a8f65615a36a92c46e40349c2b66c733d0916`. The local retail binaries and private EDF4.1 MAC/MAD/mission data are research inputs only, not repository payloads.
- The latest inspected original project baseline R340 is explicitly **source-only**: 21 original EDF4.1 missions × OFFLINE/ONLINE inputs across four maps are a builder target, not 21 observed EDF6 Windows gameplays. The MissionBundle/navigation runtime acceptance gates remain open. No installable or live NPC/online qualification is asserted by RC7.
- Reproducible public tests for this site are `python3 tools/check_static_site.py`, `node --check assets/site.js`, the RC6 shader DAG checker (on a separately supplied external add-on archive) and `sha256sum -c SHA256SUMS.txt` after regeneration. A green static site does **not** validate original Havok runtime.
