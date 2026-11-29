# EDF Technical Knowledge Wiki — RC9 candidate (review branch, no Pages deployment)

**Prepared:** 29 November 2026. **Destination:** `research/kh-semantic-reconciliation` only. This candidate is not a release to `main` or the live GitHub Pages wiki.

### Dedicated source-page corrections following the original comparison audit

- Reopened the latest original EDF4.1→EDF6 MissionPack master (R340) and integrated the previously unrepresented **R315/R323–R325 HillyCity collision key/face progression** into the existing EDF6 Havok shape-key reference. R315's historical R190 readback covers 253 compressed meshes, 991 sections, 86,774 primitives and 153,587 local source faces; R323's face/material parity did not reproduce the required final file SHA, while R325 recovered byte-identical R195b and independently checked 253/253 full native/source faces, materials, Aabb4/Aabb5 and SIMD key coverage. This is original-source/offline validation, **not** an in-game map owner, first-hit or NPC-pass result.
- Separately checked all 58 older source-deleted fact IDs without a named successor for retained article anchors and historical evidence grades (38 unverified, 15 static, 5 contributor-verified), keeping source removal distinct from invalidation. The full per-ID triage and the 55-row dedicated crosswalk semantic disposition are recorded in `KH_SOURCE_DELTA_REVIEW.md`; no obsolete route was promoted to a runtime fact.

- The previously imported 25 November Knowledge Hub observations were present in specialist articles, but two older <code>kh-crosswalk-*</code> pages still omitted newer source sections. Added the three-game <code>GameObjectBase</code> SGO file-cache/name lookup (five source rows), including its unresolved EDF5 history and absent live dereference, and the deferred-lighting fog/cubemap load comparison (ten source rows), including EDF5/6 weather-owned volumes, the 25×25×25 grid and no proven gameplay hot reload.
- The source ledger's 55 nonexact rows are literal mismatches, not necessarily missing behavior. **15** are now directly reconciled on their canonical dedicated pages; the remaining 40 were subsequently checked against the dedicated radar, save-data, UI menu, lighting, weapons and damage pages and found to be semantic/provenance matches rather than absent mechanics. See `KH_SOURCE_DELTA_REVIEW.md`. No new source claims were promoted to runtime evidence. Existing page URLs and fact anchors remain intact, with two refreshed search texts and no publication to <code>main</code> or Pages.
- Separately resolved the source-semantic status of the <strong>16 genuinely changed old crosswalk rows</strong>: eight attribution/commentary updates and eight technical changes across radar first-draw colors, per-game save cryptography/headers, and the corrected settings-menu dispatcher/class mapping. The later technical meanings were already integrated in those three dedicated pages; no new duplicate engine claims were inserted. The other 105 old crosswalk rows were text-identical relocations, not technical deletions.

### Continued 29 November source audit: remaining comparison topics and successor precedence

- Reopened the original 25 November Knowledge Hub export and complete 74-removed-record ledger; reviewed the 16 named successor anchor cases, retaining the original IDs and historic source wording where appropriate. Corrected misleading legacy paragraphs in EDF5 decal/particle/effects, map-instancing, Umbra class and EDF6 Havok ownership notes. Specific contradictions resolved include <code>DecalBase+0x138</code> as a registration/singleton flag, hard decal eviction destroying the object, full <code>EffectLimitter</code> pools refusing new spawns, and <code>ModelDebris</code> not representing building rubble. Historic uncertainty and a later correction are now visibly separated.
- Read the nine remaining smaller source comparisons — <strong>effect pools (14), limb regrowth (13), post-process chain (13), lock-on (12), mission select (11), bullet hits (9), evasive boarding (7), corpses (6), enemy targeting (3)</strong> — and added scoped three-game or EDF5/6 tables to four existing documentation references (**88 source rows grouped at topic level**). The EDF6 bullet queue, lock-on author verification, corpse timer, movement-state transitions, complete regrowth InitParams and new temporal-postpass gameplay remain explicitly unqualified.
- Completed a further source-topic review of all <strong>45 building-destruction crosswalk rows</strong> in the existing MAPO T50/CrashModel specialist reference: damage gates, per-part records, deferred rubble creation, body life cycles, <code>_gr</code> pairs, break-effect identifiers and G-buffer decal receivers. A precise paired native EDF5/EDF6 map finding supersedes an ambiguous crosswalk analogy: **EDF5 has no EDF6-like T50/p58 tables at <code>+0x50/+0x58</code> in the matched case**. No new rubble, crash physics or decal patch was run in the game.
- The cumulative branch's comparison-topic accounting is now **652 source rows**, including **629 from all 24 topics that had no dedicated crosswalk page**, plus 23 lighting rows already associated with a dedicated topic page. These counts mark scoped semantic sections, **not 652 individually proven engine facts, 629 exhaustive per-row reconciliations, or completion of the broader changed/removed ledger**. Existing article URLs, source attributions and build qualifiers were preserved; 10 HTML search records updated, no retail assets copied. All changes remain on the review branch, with neither <code>main</code> nor Pages touched.

## RC9 candidate: semantic corrections and five cross-game comparison domains

- Audited the 14→25 November Knowledge Hub changed/removed ledger beyond raw ID counts. Of 113 changed claim texts, many are editorial/reference changes; seven priority technical candidates were checked against existing RC2 KH pages and already had the newer interpretations there. The **separate Nephila conversion article** still repeated an earlier EDF4.1 DLC `0.01` claim as fact: it now identifies the number as a historical, no-longer-corroborated attribution while retaining the positional-versus-named parameter mismatch.
- Checked all 16 named successor anchors among the 74 removed historical facts; all exist in the current KH articles. A removed source record is **not** presumed technically false, and no historical anchors were mechanically deleted.
- Integrated source comparisons from five otherwise page-less Knowledge Hub crosswalk domains into four existing technical overview pages: **74 game-state**, **44 threads**, **30 frame-pacing**, **43 decals** and **42 netcode** source rows (233 comparison rows grouped by topic). The new material distinguishes build-specific offsets, observed versus inferred behavior, cross-game incompatibilities and missing runtime tests. This is topic-level semantic reconciliation, **not** individual certification of 233 engine assertions or closure of the 629-row page-less queue.
- Corrected an outdated EDF5 decal uncertainty: a later static source pass resolves that hard eviction deletes the decal. Added the EDF5/EDF6 lifetime/manager/layout and spawner comparison, G-buffer `g_xgl_id == 1` receiver restriction and the absence of the same projected-decal system in EDF4.1; no decals-on-rubble mod was runtime qualified.
- Differentiated mission-script state, UI network-location enum, online-mode selection, pause-menu bit and effective pause mask; documented renderer-versus-game-thread ownership and different limiter behavior in EDF4.1/5/6. Netcode comparison separates Steamworks/EOS transport, sync masks, scripted start barriers, hit ownership, final-mission join gates, world snapshot and stock host-migration uncertainty.
- Search records updated for only the five changed HTML articles, existing article IDs/URLs preserved. Static verification is recorded separately in `BETA_SMOKE_CHECKLIST.md`. The candidate contains **no retail game files, copied source archives, new runtime tests or live-site deployment**.

### Additional reconciliation committed to the same review branch

- Reopened the **original 25 November Knowledge Hub ZIP from Library** and directly checked `crosswalk/hud-drawing.md`, `hud-regions-and-sprites.md`, `world-to-screen.md`, `split-screen.md`, `depth-precision.md` and `object-identity.md`. Added 189 additional comparison-source rows' topics (133 HUD/projection/split-screen, 24 depth and 32 object identity), bringing the branch's new comparison sections to 422 source rows across eleven domains. These are source rows grouped by topic, **not** independent discoveries or individual runtime tests.
- Extended the existing cross-game HUD reference rather than adding duplicate KH fact copies: camera-owned draw lists versus `HUi*` gauge layouts, precise per-view job/list/visibility routes, EDF5/6 root-pivot and 0.7/48-px rules versus EDF4.1 model-depth scaling, layout-derived positions, renderer-sized view rectangles, font wrapping versus direct 512-unit drawing, DDS sheets versus 3D models, per-controller glyph selection, and `world-to-screen` helper's EDF6 viewport-origin difference. Scoped the source-reported EDF6 split-screen harness observation separately from EDF4.1/EDF5 static paths.
- Reconciled the depth target format and standard-Z scene projection: EDF4.1/EDF5's single 0.1–1000 m scene range versus EDF6's separate 500–20000 m far pass; depth quantization is analytical, not an observed flicker test. The shared dormant reversed-Z selector has incomplete clear/shader dependencies and remains **unverified as a retail feature or working mod**.
- Added a cross-generation live-object identity table: RTTI class versus subtype SGO, team field versus directional hostility, player-link checks versus SoldierBase NPCs, text lookup versus screen nameplates, and team-colored radar dots versus per-kind icons. Preserved the contradictory EDF5 SGO name-pointer reading as **unverified**, and retained the contributor-reported Mission Restart crash from writing the EDF5 team field directly.
- Added discoverability from Gameplay &amp; AI, refreshed only three modified HTML search records and retained every existing article URL. No GitHub Pages deployment or modification of `main` is part of this update.

### Further four-topic Knowledge Hub reconciliation on the review branch

- Re-read the original 25 November Knowledge Hub crosswalks for **deferred lighting/reflections (23 rows), webs/map collision (27), pickups (25) and online kill credit (22)**, then checked their EDF4.1/5/6 native research records. Integrated **97 more source comparison rows at the topic level**, reaching 519 topic-level rows covered by the branch's comparison sections. This is **not** an assertion of per-row runtime verification or completion of the 629 initially page-less crosswalk rows.
- Explained the three opaque deferred fog paths, the different shadowless lighting treatment and map/weather-owned local cubemap lifecycle (including EDF6's developer-preview reload, not a demonstrated gameplay hot reload). Preserved separate forward material fog and the original no-pixel-parity boundary.
- Separated the spider-web bullet head, ten Verlet nodes and segment collision filter; EDF5's excluded map layers and EDF6's map-inclusive collector cannot be generalized into an untested EDF5 head-stop or universal wall immunity. Qualified the thin-cave-wall report as an interpretation.
- Added distinct EDF4.1/5/6 <code>DropItemManager</code> and crate-Unit layouts and soldier/seat pickup radii. Distinguished successful crate pickup, healing, animation effects and online claim arbitration.
- Separated transport of lethal hits, local-controller kill counters, TeamManager merit and crate-drop spawning authority. EDF5 host-gated spawn and EDF4.1 owner-gated spawn are backed by different source paths; the EDF6 drop-owner comparison was explicitly absent from this source round.
- Source attributions and original reference IDs preserved; no private binaries or game assets included. Four existing HTML pages and their search entries changed, with no new article URLs or GitHub Pages action.

### Historical GST/MST correction after crosswalk audit

- Checked <code>crosswalk/save-data.md</code> against the existing KH page and three original generation-specific Knowledge Hub source files. The newer save-data crosswalk was already integrated, but the older generic GST/MST article still contradicted it.
- Superseded the obsolete claim that EDF4.1, EDF5 and EDF6 share encryption key and IV. Documented the game-specific AES-CTR, file-name derivation, header sizes, CRC family and SteamID64 placement, with the EDF5 internal filename source and game-runtime save-reload caveats retained.
- Corrected an incompatible legacy count of 2,068 × 12-byte weapon entries to 2,048 for EDF5/EDF6 (0x7CFC–0xDCFC or 0x7D08–0xDD08 = 0x6000 bytes). EDF4.1's older four-byte owned-weapon layout remains separate. This is a contradiction fix, **not** another new 18-row Knowledge Hub import.

---

## Previous RC8 public release

**Update date:** 29 November 2026. **Target:** public GitHub Pages site on `main`.

## RC8: missing source connections, revised class identity and outstanding source-ledger accounting (29 November 2026)

- Reconciled the original EDF4.1 147-script R166–R178 source analysis into the missions/RMPA reference. Recorded **458 route sets, 3,999 waypoints, 6,470 source link references**, the two inactive dangling M995 targets, 306 friend-handle routing witnesses, and the separate native 2,000 CreateEnemy / 205 enemy handle-route evidence. This is a source/CFG census, not a game-runtime route test; kept the earlier 141-mission EDF5 audit separately scoped.
- Promoted the R276/R301 original EDF6 native filter construction: 32×32 initial matrix, 141 pair updates, startup 18↔22 allowed vs. 18↔23 blocked, the live-body `+0x8C` query and later write/notification path. Clarified that initial layer table bits do not assert actual NPC first contact or final runtime body filter.
- Linked native `hknpCompressedMeshShape::queryAabb` R312–R314 to section stride, key decomposition, child-parent key prefix, **`hit+0x4C` shapeKey and separate `hit+0x48` bodyID**. Independently disassembled the original DLL index extraction around `0x15A992D–0x15A9956`; no actual accepted M158/M304 hit is claimed.
- Reconciled the 19 November Knowledge Hub building-destruction comparison across EDF4.1/EDF5/EDF6: part-breaking slot/callback differences, 0x38 versus 0x120 record widths, layer-30 EDF5 rubble sinking versus EDF6's `State_Wipe`, and a substantive **`ModelDebris` != `MapObject_CrashModel`** correction. Corrected the earlier EDF5 article that had left ModelDebris's role unresolved.
- Recorded the actual R337→R340 project boundary: 21 original-source mission pairs across four map families/nine supported weathers as an offline stage; the latest R340 installed-CPK-only builder and its 118+4 tests are **source-only**, not a Windows game replay or an installable MissionBundle. Earlier R338/R339 preconverted archive distribution is superseded as the intended builder architecture.
- Expanded `RESEARCH_RECONCILIATION.md` with the untouched Knowledge Hub ID-level queue: 1,313 changed existing facts (113 claim texts), 74 removed yet anchored IDs, 121 removed crosswalk rows (105 relocated), 794 new/relocated rows (629 without a dedicated crosswalk page). These numbers are **audit units, not a claim of equally many missing technical facts**. This RC8 batch does not finish the queue.
- Refreshed the six modified article search texts from the rendered content, kept catalog IDs/URLs stable and rechecked static links, fragments, JS and checksums. No original game binaries, commercial assets, private coordinates, conversion output or third-party source packages were committed.

## Historical RC7: full original Hornetcave NAV topology and native friend-position ray (29 November 2026)

- Reconciled the original-source EDF4.1→EDF6 MissionPack research master (v3.67, R340, 28 November) against the wiki's November 17 navigation article, without confusing source-generated neutral HKT with retail EDF6 NAV or with a qualified playable patch.
- Added the R145/R146/R239 source-to-native case for <code>IG_HORNETCAVE01</code>: 27,440 complete original collision triangles form one 3D component, but 6,354 selected upward triangles form 21 components. The generated LOW/HIGH 110-tile/8,294-face HKT outputs likewise have 21 **face-level** components despite one connected **section** graph; 8,286/8,294 exact original face owners are qualified, eight are explicitly unqualified. The fact that authored M146 squad candidate faces lie in different components is already explained by the upward original source subset; no unwarranted claim of a broken serializer.
- Added the real M158 route-versus-spawn counterexample: 10/10 original waypoints are supported and 18/18 authored route edges have static HKT face routes, but the authored squad spawn is 13.9384 m above the candidate floor. The R172 original-MAD geometry model of a ceiling +1.0147 m and floor −13.9384 m is retained as an **offline geometric observation**, with the **incorrect earlier `sourceY+20` native-ray interpretation explicitly superseded**.
- The original SHA-pinned EDF6 DLL and the later R277/R278/R305/R306 evidence establish the actual scripted 1011/1012 forced upward branch, layer-22 world ray to +1000 followed by a downward ray to −1000, return Y+0.01 on accepted contact, actual `NpObjectCreatePosCollector` nearest-accepted-hit logic and selected body-ID writeback. Independently rechecked the exact `0x1B0B74` flag writer and subsequent `0x1B0B84 → 0x1D8B40` native call. Flag bit semantics, actual M158/M304 body/first-hit and gameplay NPC position remain **unobserved**.
- Linked the added findings from the general HKT/NVMD compatibility reference, updated README/search and documented the remaining Library-based integration queue in `RESEARCH_RECONCILIATION.md`. No original retail DLL, derived HKT/NVMD, raw map/mission coordinates, game assets or third-party program archives are included.

## RC6: AO execution trace and expanded map shader color expression census (29 November 2026)

- Independently re-opened the exact original EDF6 `EDF.dll` (SHA-256 `0d5092393a1b9d8f1b75b0c93d8a8f65615a36a92c46e40349c2b66c733d0916`). Its renderer CPU code calls the AO processor at RVA `0x1177610`; this executes at half resolution, selects linear depth, executes both Alchemy programs in sequence and repeats the two directional blur programs under the configured iteration count.
- Verified the AO-output object stored at `AO+0x110` (equivalent to `renderer+0xE28`) and read by deferred-combine setup, which binds its SRV at `t9`. The three conditional lighting programs at file offsets `0x1FC9A90`, `0x1FCD4B0`, `0x1FD1540` share `g_ambient_occlusion t9` in their reflected resource contracts; CPU code issues their combine `Dispatch`, grouped by `ceil(width/16)` and `ceil(height/16)`. File offsets differ from article RVAs by exactly `0x1E00`.
- The precise AO→SRV `t9`→executed combine dataflow, previously open after RC5, is now **static native-code evidence**, not merely resource compatibility. The actual blur/sampling math, individual branch frequency, runtime texture contents, sRGB path and final pixel parity have **not** been proved by an in-game frame capture.
- Re-audited all 169 EDF6 named shader DAG records in the external Blender MDB add-on 1.9.4.0040. A reproducible, normalization-based check detects the algebraic `b+f*(1−b)` pattern in **57 programs**, including **26 `SND_MAP_*` families**, on all three RGB roots. The seven-family subset in the prior working summary was incomplete; the base `SND_MAP_OBJECT`, `SND_MAP_BUILD_BASIC`, `SND_MAP_BUILD_WINDOW` and `SND_MAP_CAVE_NOOCC` also qualify. This does **not** mean `b` and `f` have identical semantics, and says nothing about the distinct FMB FieldRender shader.
- Published an independent checker `tools/audit_edf6_whitening.py` that accepts the researcher's externally supplied ZIP. It contains no game bytes or copied third-party program content. Added cross-links to the shader guide, general Shaders entry, community rendering note and cross-generation lighting note; the historical RC4/RC5 limits remain legible but explicitly superseded where later direct CPU evidence closes them.

## Previous RC5 source-expansion release

## RC5: deeper cross-source shader/MAE/AO audit (28 November 2026)

- Audited all 169 EDF6 shader names in the supplied Blender pixel-expression catalog: 133 Deferred graphs, 43 Forward graphs, 10 with both; 64 map-family names. Added a complete 64-row stage and fixed sampler/UV census to the native MDB shader guide. This is named shader-program metadata, not a runtime permutation count.
- Recovered the previously omitted third legacy field program, `SND_MAP_FIELD_PARALLAX` (186 Deferred DAG nodes). Independently reconciled its single height-dependent UV displacement, original dirt UV1 and packed height texture with Ktaro's `material.hlsli` source. Clarified that it is not FMB FieldRender.
- Calculated all reachable Deferred pixel-output dependencies for Tree, Field_Basic, Field_Parallax and map-object AO variants. Confirmed that `light_smooth` is unused by the three named Deferred graphs; Tree's declared `metallic` is likewise not used. Verified `SND_MAP_OBJECT_NOAO_LIGHT` still samples `param_occlusion` in its normal output; a shader-name substring alone does not specify the final AO behavior.
- Re-parsed the original `EDF.dll` compute shader token streams: all seven AO programs are valid `cs_5_0` DXBC with declared workgroups `8×8` (depth/composite/utility), `128×1`/`1×128` (Alchemy), and `136×1`/`1×136` (blurs). Orientation and two-pass order are inferences, not measured CPU dispatches; blur sampling math and `t9` resource alias remain open.
- Reconciled `_sun[5]` across two independent codebases: the Blender MAE reader gives it the flat key `SunMaskTexture` / `mask_texture`, while Ktaro's sky shader recreation does not sample it, instead reading cubemap alpha for cloud masking. Named field identity is now documented without claiming native runtime texture use.
- Expanded source/evidence and unresolved-path notes in the central pipeline article and the Shaders documentation entry. RC4's FieldRender R×A and Tree whitening corrections remain in force. No new in-game capture, GPU parity claim or published third-party source code.

## RC4: recovered Tree/Field_Basic Deferred equations and EDF.dll AO compute inventory

- Corrected RC3's erroneous open-gap assertion. Both user-supplied Blender MDB add-on archives, `1.9.4.0015` and `1.9.4.0040`, contain byte-identical source-extracted EDF6 pixel-output DAGs for the **named** `SND_MAP_TREE` (173 nodes) and `SND_MAP_FIELD_BASIC` (152 nodes) `Deferred_0_4` programs. Recorded the family-specific albedo, specular, roughness, metallic and normal expressions, with the extracted graph's provenance and its runtime limitations.
- Corrected the over-broad statement that `b+f*(1−b)` excludes map shaders: **`SND_MAP_TREE` has the reflectance/falloff whitening equation**, independently of previously demonstrated mech/character programs. It is still **not** the FMB `MAP_FIELD_RENDER*` terrain shader. Field_Basic instead uses dirt UV1, dirt alpha, brightness-dependent weight and specular/roughness attenuation.
- Distinguished **MDB Tree** from ktaro's native **procedural tree billboard** shader (`181774880`) and **grass** shader (`181779070`, shadow `18177CC90`). The billboard has a separate 0.8 alpha cutout; the screen-pixel thinning evidence belongs to grass. Earlier source knowledge was already present in specialist articles but obscured by the RC3 crosswalk.
- Re-read seven native AO-related DXBC containers from the original archived EDF6 `EDF.dll` (SHA-256 `0d5092393a1b9d8f1b75b0c93d8a8f65615a36a92c46e40349c2b66c733d0916`): `1FEBAB0` linear depth, `1FE57E0` / `1FE7060` Alchemy AO, `1FE8A40` / `1FE9F40` AO blurs, `1FEB450` AO composite, and `1FEC0C0` output utility. All seven are created in native factory `1178250`. Documented their RDEF input/output register bindings and constant-buffer names. This recovers actual shader resource contracts, **not** numerical blur kernels, CPU dispatch order, frame resource aliases, or final `g_ambient_occlusion t9` wiring.
- Superseded RC3 language in the shader landing page, native MDB guide, cross-generation reflection notes, pipeline audit and release checklist. No original shader bytes or external source archives are redistributed on the public wiki.

---

## Previous RC3 release

## RC3: definitive FieldRender normal correction and shader-source discoverability

- Corrected the FieldRender packed normal to **`X = 2*(R*A−0.5)`, `Y = 1−2G`** in the terrain, pipeline, MDB, DDS, Knowledge Hub summary and Water comparison. This resolves the older R×B interpretation using the original September R4 DXBC operand `SAMPLE r[3].xyz, r[3].xywx, t[1].xywz, s[1]` (SHEX dword 519) and the 24 November master reconciliation (§100/§195). It is an **exact static source conclusion**; actual frame-bound textures, target layouts and final pixel parity remain separately unverified.
- Reconciled ktaro's 25 November Knowledge Hub material-family shader analysis with EDFModelUtility / Blender MDB material inventories and R18 hash-pinned shader research. Linked the **map BRDF specular equation**, scoped `snd_Map_Simple_Clip` `specular_pow` roughness mapping, **forward `light_smooth`**, BRDF/legacy dirt and LOD formulas, parallax, window, FarMap, foliage and Water from a central shader-family matrix.
- Made the already-researched **eleven `_sun` fields, cloud-mask visibility, vertical-FOV disk/halo sizing, sky-cube X orientation and AO compositor `t9` input** easy to find from the shader overview. **Superseded by RC4:** exact named `snd_Map_Tree`/`snd_Map_Field_Basic` Deferred graphs existed in the supplied Blender archives; AO compute RDEF resource contracts were also recoverable from the archived `EDF.dll`.
- Originally recorded the overly broad exclusion of map shaders from <code>b+f*(1−b)</code>. **Corrected in RC4:** named `SND_MAP_TREE` also uses this structure. The fixed FieldRender terrain ABI still must not inherit unrelated MDB <code>specular_pow</code> or <code>light_smooth</code>.
- Kept original historical source statements identifiable as **superseded** rather than deleting the evidence trail. No new runtime screenshot equality or 156-family pixel-by-pixel proof is claimed.

The corrections are editorial/source-backed and do not alter native game files, converters, shader binaries or the site's article URLs. The static verification results are recorded in `BETA_SMOKE_CHECKLIST.md`.

---

## Previous RC2 reconciliation

**Candidate date:** 28 November 2026

**Release branch:** `release/knowledge-hub-integrated-beta` (local review copy)

**Public baseline:** `5ad880ecd27b82df37756819f59172fdc76c3155`

## RC2: reconciliation since the first candidate

**Reader-facing content revision:** The Knowledge Hub source information is
integrated under ordinary technical section titles throughout the wiki.
Editorial snapshot-date headings and labels were removed from 218 article
headings and their navigation/search counterparts. Canonical fact anchors,
article links and build-specific evidence labels were retained; the original
source revision identities remain available in the provenance notes.

- Reconciled all **1,993 newly identified fact records** from the 25 November
  Knowledge Hub source revision (`5b589ca`): EDF4.1 **365**, EDF5 **400**,
  EDF6 **1,228**. This is editorial/source coverage, **not** retail runtime
  verification, a claim of new discoveries, or a redistribution license.
- Restored the cumulative **148-step editorial review** over the public
  baseline. The site remains **598 HTML files**, including **594 article
  pages**, with **595 search/catalog records** (the extra record is the home
  index). Existing article URLs are preserved.
- Revisited the three cross-generation community pages most affected by the
  changed source: save-data encryption, headers and offsets; settings menu
  dispatchers and layout/callback boundaries; radar scale, colors, bounds
  and per-edition marker behavior.
- Corrected two historical inferences whose text is no longer retained in the
  November source: an EDF4.1 Nephila DLC `0.01` value and EDF5 talk-SGO
  trailing-field semantics. Both retain explicit provenance boundaries.
- Aligned homepage credits with the source trail and updated the Materials
  Used notice to describe the reconciliation scope accurately.
- Clarified the text-reuse policy: expanded Knowledge Hub source records are
  explicitly marked as retaining the compiler's original wording, whereas
  unrelated authors' research is attributed and independently explained
  unless the individual license or permission supports verbatim reuse.
  No contributor was incorrectly described as having prohibited such reuse.

## RC2 verification and remaining gates

**Static checks:** HTML/fragment/link and search-index validation; source
record coverage; JavaScript syntax; whitespace checks; SHA256 release
manifest after regeneration. The exact local test receipt is in
`BETA_SMOKE_CHECKLIST.md`.

**Not accepted yet:** A fresh desktop and 390-pixel mobile real-browser
smoke test on the RC2 artifact. The test host can serve HTTP, but this
execution environment has no installed Chromium browser binary and thus
cannot claim a Playwright PASS. Human attribution/reuse review and explicit
owner approval for any public push or hosting change also remain required.

**Source-wording review:** A targeted comparison of 203 longer source-credited
records across 31 articles found 188 exact and 15 near-exact carryovers from
the older Megawiki archive. This establishes retained wording from the
compiled Knowledge Hub corpus, not 203 verbatim copies of the independent
authors' original documents. Originals for all 197 hajisensai-attributed
records were located; eight English matching-word runs remain flagged for
targeted editorial review, many involving field lists or technical terms.
The other contributor permission scope is not inferred from citations.

**Known research/editorial limitations:** An audit found 74 removed fact IDs
whose earlier historical source text still appears in the wiki, plus 16
probable successor IDs. They are not automatically deleted. The changed
and removed crosswalk corpus also contains 629 added source rows from 24
topics without a dedicated crosswalk article. This does not establish that
their subject matter is missing from the broader wiki, but prevents a
claim of complete crosswalk text parity. See the reconciliation audit
before making a stronger claim. Unchecked source-only and gameplay
interpretations remain labeled with their evidence scope.

**Release disposition: NO-GO for publication pending browser acceptance,
final source/reuse review and explicit owner authorization.** These gates
are independent of the completed record-level reconciliation. No public
`main` push is implied by preparing this candidate.

---

## Historical RC1 notes (20 November 2026)

**Candidate date:** 20 November 2026

The first public-beta candidate packages the complete static EDF 4.1 / 5 /
6 technical reference in a deployment-oriented form. It retains **594**
article URLs, **595** catalog/full-text records and the dedicated Materials
Used page. Content was frozen from the reconciled **R209 v10** offline site;
no new game-file research claims were added for RC1.

## Highlights

- Direct HTML article URLs and cross-linked format, shader, mission,
  collision, navigation, scripting and engine reference content.
- Full-text search, topic/game filters, in-page anchors, research notes
  and dark/light display.
- Central source/contributor acknowledgments and explicit native,
  source-derived, illustrative and unresolved evidence boundaries.
- Recent technical refinements include EDF6 shader register/constant maps,
  EDF5/EDF6 Humanoid climb ABI, and complete original EDF4.1 SK map
  LOW/HIGH HKT/NVMD structural and map-RMPA graph comparisons.

## Offline checks already passed

- 598 HTML files, exactly one primary heading per page, unique IDs and
  valid language/viewport metadata.
- 13,436 internal resource/link references and 6,848 fragment references,
  with no missing target or duplicate ID.
- 594 article pages and 595 catalog/search identities.
- Local JavaScript syntax; deterministic package integrity and SHA256
  manifest. Prior simulated search/controller suites are historical
  checks, not fresh real-browser acceptance.

## Not yet claimed

- Real desktop/mobile web-browser acceptance of this RC.
- Retail EDF runtime correctness of every described interpretation.
- Exhaustive verification of every source and external web link.
- A license or permission to redistribute externally authored original
  datasets, binaries, images or tool source.

## Release disposition

**Review candidate — not live.** Publication remains conditional on the
short smoke checklist, final credits/reuse review and explicit owner
approval for the public repository or host.
