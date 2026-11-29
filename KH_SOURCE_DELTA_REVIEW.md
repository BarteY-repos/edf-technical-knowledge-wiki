# 25 November Knowledge Hub: source-semantic delta disposition

Editorial check: 29 November 2026. Source: original 25 November Knowledge Hub export and the 28 November source-row ledger. Destination: the existing offline/static Megawiki pages on the research branch, **not** a published runtime certification.

## Photo-mode source relocation and distinct new facts (29 November check)

Compared the original 14 November `edf5/photo-mode.md` / `edf6/photo-mode.md` with the 25 November `edf5/pause-free-camera-post.md` / `edf6/pause-free-camera-post.md`, keyed by fact ID and complete claim line. **25 moved fact IDs** (14 EDF5, 11 EDF6) retain byte-identical `- [grade]` claim lines; their newer source paths are now noted in the existing camera appendices. There are **five genuinely new fact IDs** in the two destination files, and all five already have distinct anchors in other current wiki articles:

| New source fact ID | Existing destination anchor |
| --- | --- |
| `edf5-pause-clocks` | [`kh-edf5-system.html#kh-edf5-pause-clocks`](articles/kh-edf5-system.html#kh-edf5-pause-clocks) |
| `edf5-pause-no-redraw-request` | [`kh-edf5-system.html#kh-edf5-pause-no-redraw-request`](articles/kh-edf5-system.html#kh-edf5-pause-no-redraw-request) |
| `edf5-pause-safe-update` | [`kh-edf5-system.html#kh-edf5-pause-safe-update`](articles/kh-edf5-system.html#kh-edf5-pause-safe-update) |
| `edf5-post-chain-dispatch` | [`kh-edf5-rendering.html#kh-edf5-post-chain-dispatch`](articles/kh-edf5-rendering.html#kh-edf5-post-chain-dispatch) |
| `edf6-post-chain-dispatch` | [`kh-edf6-rendering.html#kh-edf6-post-chain-dispatch`](articles/kh-edf6-rendering.html#kh-edf6-post-chain-dispatch) |

The absent-in-new-file older IDs (4 EDF5 and 3 EDF6) are not automatically invalidated. This check confirms source-ID presence and article placement, **not** fresh disassembly, full claim-level source parity, or game runtime behavior.

## Dedicated crosswalk rows without exact string matches

The ledger marked **55** new/relocated source rows `source_text_not_exact_in_article` because the complete source *sentence* was not copied literally. That is a string comparison, not a missing-meaning verdict. Compared each group with the existing dedicated page; 15 technically useful source rows had already been added in the preceding dedicated-page pass, and the remaining **40** have their relevant semantics or attribution represented already. They do not justify inserting duplicate engine assertions.

| Source lines | Rows | Destination, semantic disposition |
| --- | ---: | --- |
| `crosswalk/damage-numbers.md:79` | 1 | `kh-crosswalk-damage-numbers.html#damage-event-and-hit-message`: attribution/source date; no extra damage route |
| `crosswalk/deferred-lighting-reflections.md:135–145` | 11 | `kh-crosswalk-deferred-lighting-reflections.html#nov25-deferred-fog-position` and `#nov25-local-cubemap-map-weather-lifecycle`: three fog variants, forward-pass boundary, map/weather cubemap lifetime, author/date |
| `crosswalk/gameobjectbase.md:297–301` | 5 | `kh-crosswalk-gameobjectbase.html#nov25-gameobjectbase-sgo-cache-identity`: constructors, per-title offsets and name-cache conflict, with static-only grade |
| `crosswalk/ported-objects-weapons.md:590` | 1 | `kh-crosswalk-ported-objects-weapons.html#weapon-table-categories-key-weapon-table-category-number`: source attribution of authored port mapping, with credit clarified |
| `crosswalk/radar-and-map-bounds.md:609,612,615–620` | 8 | `kh-crosswalk-radar-and-map-bounds.html`: map bounds; colors initialized at *first draw*; 200-range, scale, icon and height formulas; later EDF4.1/scale attribution added |
| `crosswalk/save-data.md:629–631,633–638` | 9 | `kh-crosswalk-save-data.html`: game-specific AES/MD5 derivation, 0x18/0x20/0x14 headers, CRC-32 vs CRC32C, weapon representations and per-title offsets |
| `crosswalk/ui-settings-menus.md:712–727,729–731,733` | 20 | `kh-crosswalk-ui-settings-menus.html`: 3D EDF4.1 panels versus layout callbacks, native row counts, five ID dispatches, pointer/keyboard differences, unverified limits |
| **Total** | **55** | **15 already expanded; 40 source-string discrepancies semantically accounted for, no new runtime test.** |

The 40-row disposition is about the **meaning in the dedicated articles**, not about exact editorial duplication, and not an individual original-binary replication of each row. In particular, the source's `Added:` and `Confidence:` lines were inspected as provenance and evidence scope, not silently counted as new behavior. The original 25 November source still governs if a future wording dispute is found.

## Older fact IDs absent from the later export, with no named successor

All **58** fact IDs below remain present as `#kh-<id>` anchors in their existing articles; each destination and anchor was checked on disk. The table records the earlier source's *evidence grade* and a preservation triage, not an independent proof of the technical claim. The later export's omission is **not** a refutation.

- **Historical route/question**: the earlier source marked it unverified. Keep it as an archived proposal or open problem; do not promote to a successful native patch or gameplay test.
- **Static retained**: source-level code/asset reading, subject to its original binary and caveats; no newer contradictory experiment was inferred merely from source removal.
- **Contributor observation**: earlier source labelled a play/harness observation verified. Not repeated by this pass.
- **Later source takes precedence**: older conclusion should be read only with the newer, explicitly narrower finding.

| Game | Preserved earlier fact and destination | Earlier grade | Triage |
| --- | --- | --- | --- |
| EDF41 | [`edf41-bgm-jukebox-hooks`](articles/kh-edf41-sound.html#kh-edf41-bgm-jukebox-hooks) | static | Static retained |
| EDF41 | [`edf41-building-lod-route`](articles/kh-edf41-map-lod.html#kh-edf41-building-lod-route) | unverified | Historical route/question |
| EDF41 | [`edf41-follow-route`](articles/kh-edf41-squad-follow.html#kh-edf41-follow-route) | unverified | Historical route/question |
| EDF41 | [`edf41-offline-caps-open`](articles/kh-edf41-online-caps.html#kh-edf41-offline-caps-open) | unverified | Historical route/question |
| EDF41 | [`edf41-offline-caps-route`](articles/kh-edf41-online-caps.html#kh-edf41-offline-caps-route) | unverified | Historical route/question |
| EDF41 | [`edf41-tree-lod-route`](articles/kh-edf41-map-lod.html#kh-edf41-tree-lod-route) | unverified | Historical route/question |
| EDF5 | [`camera-final-matrix`](articles/kh-edf5-camera.html#kh-camera-final-matrix) | static | Static retained |
| EDF5 | [`camera-first-person-feasibility`](articles/kh-edf5-camera.html#kh-camera-first-person-feasibility) | unverified | Historical route/question |
| EDF5 | [`camera-push-into-character`](articles/kh-edf5-camera.html#kh-camera-push-into-character) | verified | Contributor observation |
| EDF5 | [`decal-building-chunks`](articles/kh-edf5-decals.html#kh-decal-building-chunks) | unverified | Historical route/question |
| EDF5 | [`decal-hard-removal-question`](articles/kh-edf5-decals.html#kh-decal-hard-removal-question) | unverified | Later source takes precedence |
| EDF5 | [`dropitem-spawn-no-owner-upstream`](articles/kh-edf5-drop-items.html#kh-dropitem-spawn-no-owner-upstream) | unverified | Historical route/question |
| EDF5 | [`edf5-bgm-open`](articles/kh-edf5-sound.html#kh-edf5-bgm-open) | unverified | Historical route/question |
| EDF5 | [`edf5-building-lod-route`](articles/kh-edf5-map-lod.html#kh-edf5-building-lod-route) | unverified | Historical route/question |
| EDF5 | [`edf5-follow-route`](articles/kh-edf5-squad-follow.html#kh-edf5-follow-route) | unverified | Historical route/question |
| EDF5 | [`edf5-follower-bar-projection`](articles/kh-edf5-talk-subtitles.html#kh-edf5-follower-bar-projection) | static | Static retained |
| EDF5 | [`edf5-hornet-subtypes`](articles/kh-edf5-object-classes.html#kh-edf5-hornet-subtypes) | static | Static retained |
| EDF5 | [`edf5-moving-ground-open`](articles/kh-edf5-character-control.html#kh-edf5-moving-ground-open) | unverified | Historical route/question |
| EDF5 | [`edf5-moving-ground-route`](articles/kh-edf5-character-control.html#kh-edf5-moving-ground-route) | unverified | Historical route/question |
| EDF5 | [`edf5-offline-caps-open`](articles/kh-edf5-online-caps.html#kh-edf5-offline-caps-open) | unverified | Historical route/question |
| EDF5 | [`edf5-offline-caps-route`](articles/kh-edf5-online-caps.html#kh-edf5-offline-caps-route) | unverified | Historical route/question |
| EDF5 | [`edf5-photo-mode-open`](articles/kh-edf5-photo-mode.html#kh-edf5-photo-mode-open) | unverified | Historical route/question |
| EDF5 | [`edf5-photo-mode-route`](articles/kh-edf5-photo-mode.html#kh-edf5-photo-mode-route) | unverified | Historical route/question |
| EDF5 | [`edf5-photo-mode-route-2`](articles/kh-edf5-photo-mode.html#kh-edf5-photo-mode-route-2) | unverified | Historical route/question |
| EDF5 | [`edf5-post-chain-shaders`](articles/kh-edf5-photo-mode.html#kh-edf5-post-chain-shaders) | static | Static retained |
| EDF5 | [`edf5-run-over-open`](articles/kh-edf5-run-over.html#kh-edf5-run-over-open) | unverified | Historical route/question |
| EDF5 | [`edf5-run-over-route`](articles/kh-edf5-run-over.html#kh-edf5-run-over-route) | unverified | Historical route/question |
| EDF5 | [`edf5-subtitle-route`](articles/kh-edf5-talk-subtitles.html#kh-edf5-subtitle-route) | static | Static retained |
| EDF5 | [`edf5-tree-lod-route`](articles/kh-edf5-map-lod.html#kh-edf5-tree-lod-route) | unverified | Historical route/question |
| EDF5 | [`edf5-web-arrow-route`](articles/kh-edf5-stingers-webs.html#kh-edf5-web-arrow-route) | unverified | Historical route/question |
| EDF5 | [`edf5-web-open`](articles/kh-edf5-stingers-webs.html#kh-edf5-web-open) | unverified | Historical route/question |
| EDF5 | [`input-elements-pressed-byte`](articles/kh-edf5-input.html#kh-input-elements-pressed-byte) | unverified | Historical route/question |
| EDF6 | [`camera-effect-gate`](articles/kh-edf6-hud.html#kh-camera-effect-gate) | static | Static retained |
| EDF6 | [`cpk-toc-base`](articles/kh-edf6-file-formats.html#kh-cpk-toc-base) | static | Static retained |
| EDF6 | [`edf6-bgm-hook-sites`](articles/kh-edf6-sound.html#kh-edf6-bgm-hook-sites) | static | Static retained |
| EDF6 | [`edf6-building-lod-route`](articles/kh-edf6-map-lod.html#kh-edf6-building-lod-route) | unverified | Historical route/question |
| EDF6 | [`edf6-follow-route`](articles/kh-edf6-squad-follow.html#kh-edf6-follow-route) | unverified | Historical route/question |
| EDF6 | [`edf6-moving-ground-open`](articles/kh-edf6-character-control.html#kh-edf6-moving-ground-open) | unverified | Historical route/question |
| EDF6 | [`edf6-moving-ground-route`](articles/kh-edf6-character-control.html#kh-edf6-moving-ground-route) | unverified | Historical route/question |
| EDF6 | [`edf6-offline-caps-route`](articles/kh-edf6-online-caps.html#kh-edf6-offline-caps-route) | unverified | Historical route/question |
| EDF6 | [`edf6-photo-mode-open`](articles/kh-edf6-photo-mode.html#kh-edf6-photo-mode-open) | unverified | Historical route/question |
| EDF6 | [`edf6-photo-mode-route`](articles/kh-edf6-photo-mode.html#kh-edf6-photo-mode-route) | unverified | Historical route/question |
| EDF6 | [`edf6-post-chain-shaders`](articles/kh-edf6-photo-mode.html#kh-edf6-post-chain-shaders) | static | Static retained |
| EDF6 | [`edf6-run-over-open`](articles/kh-edf6-run-over.html#kh-edf6-run-over-open) | unverified | Historical route/question |
| EDF6 | [`edf6-run-over-route`](articles/kh-edf6-run-over.html#kh-edf6-run-over-route) | unverified | Historical route/question |
| EDF6 | [`edf6-subtitle-route`](articles/kh-edf6-talk-subtitles.html#kh-edf6-subtitle-route) | static | Static retained |
| EDF6 | [`edf6-tree-lod-route`](articles/kh-edf6-map-lod.html#kh-edf6-tree-lod-route) | unverified | Historical route/question |
| EDF6 | [`edf6-web-arrow-route`](articles/kh-edf6-webs.html#kh-edf6-web-arrow-route) | unverified | Historical route/question |
| EDF6 | [`edf6-web-open`](articles/kh-edf6-webs.html#kh-edf6-web-open) | unverified | Historical route/question |
| EDF6 | [`map-object-layers`](articles/kh-edf6-bullet-collision.html#kh-map-object-layers) | static | Later source takes precedence (nonexclusive layers) |
| EDF6 | [`mapb-mapo-layout`](articles/kh-edf6-file-formats.html#kh-mapb-mapo-layout) | static | Later source takes precedence (MAPO +0x18 target) |
| EDF6 | [`settings-analogues-likely`](articles/kh-edf6-ui.html#kh-settings-analogues-likely) | unverified | Later source takes precedence |
| EDF6 | [`shield-guard-test`](articles/kh-edf6-weapons.html#kh-shield-guard-test) | static | Static retained |
| EDF6 | [`soldier-action-states`](articles/kh-edf6-player.html#kh-soldier-action-states) | static | Static retained |
| EDF6 | [`ui-button-hit-test-center`](articles/kh-edf6-ui-weapon-select.html#kh-ui-button-hit-test-center) | verified | Contributor observation |
| EDF6 | [`ui-weaponselect-label-hide`](articles/kh-edf6-ui-weapon-select.html#kh-ui-weaponselect-label-hide) | verified | Contributor observation |
| EDF6 | [`ui-weaponselect-layout-edit`](articles/kh-edf6-ui-weapon-select.html#kh-ui-weaponselect-layout-edit) | verified | Contributor observation |
| EDF6 | [`ui-weaponselect-per-column-scroll`](articles/kh-edf6-ui-weapon-select.html#kh-ui-weaponselect-per-column-scroll) | verified | Contributor observation |

Specific precedence checks:

- EDF5 `decal-hard-removal-question` proposed that a manager eviction might only untrack visible decals. The 25 November static deletion-path result in `kh-edf5-decals.html` supersedes that interpretation; visibility effects still require a live capture.
- EDF6 `settings-analogues-likely` relied on EDF5 class-name analogy. Directly mapped EDF6 settings `Item`, row bounds and five dispatchers in `kh-crosswalk-ui-settings-menus.html` now take precedence; no need to delete the historical anchor.
- EDF6 `map-object-layers` preserved the static map/building creator callsites but made an exclusive claim about layers 15/16/17/18/20. The newer ktaro `Class-Layer` source (`edf6/bullet-collision.md#class-layer-8-14-15-17-19-22-29`) also assigns layer 17 to `EventAnimationObject`, `EventHelicopter`, `FarEventObject` and `CaveWall`, and layer 15 to `AntHill`. The specialist now removes that unsupported exclusivity while retaining the historical callsite provenance. Class census is not fresh runtime coverage of every constructor.
- EDF6 `mapb-mapo-layout` retained the old raw assertion that the MAPO 0x1C-byte per-record entry's `+0x18` pointer targets the `+0x58` table. The later `mapo-per-record-entry` source corrects it to the `+0x10` array of (int, int, float) entries, based on a subsequent study of 92 shipped MACs. The original raw text is kept for provenance but now has a warning linking directly to the corrected canonical entry; new parsers/writers should use the newer target interpretation. No new parser test was performed.
- EDF5 `decal-building-chunks` and `dropitem-spawn-no-owner-upstream` are still explicitly bounded questions; a lack of region-removal callers or an owner at one level does not prove final rendered fate or every upstream network path.
- Archived candidate patch bytes, offsets and hook directions in `*-route` records remain version-specific proposals. The presence of a precise address does not make them safe/tested instructions.
- EDF6 `shield-guard-test` and `soldier-action-states` contain detailed static findings; their absence in the latest source must not cause deletion of primary evidence. `mapb-mapo-layout` and `map-object-layers` retain original trace/callsites with narrow corrections above. Compare future corrections against the R340 original-data/native-stage case and build-specific code, not against an absence-only diff.

**Unclosed gates:** individual original-native confirmation of all 58 historic conclusions, potential further replacements beyond the four documented precedence cases, live retail/runtime validity and permission to redistribute contributor content. This triage preserves provenance and makes the queue searchable; it does not claim those gates are passed.

## Changed old fact claims — separate priority queue

The same ledger lists **113** edited `claim` strings. A token-level comparison was performed to distinguish source/editorial changes from candidates that actually affect behavior. Many differences consist solely of removed `KH chat` or `round` labels, C++/AngelScript call parentheses, and renamed internal reference anchors (`...-2`, `...-3`). Do not treat such changes as a new engine observation.

Previously verified high-impact changes already present in the wiki: EDF6 offline mission-list row semantics, `GameStatus+0x6E68` armor count, extra damage UI styles and unknown-option text, EDF6 attack hooks, movement-ground collision qualification, EDF5 talk SGO and EDF4.1 DLC insect parameter correction. Historical predecessor text can remain visibly scoped; the later interpretation takes precedence.

Further targeted questions for later original-source verification: DLC kill-counter SGO member names removed from a sentence but not proven false; EDF5 camera matrix feasibility and runtime headbone transform; native collision/shape-key ownership across map and Havok versions; EDF6 control/online hook cases. Do not batch-delete historic facts to force textual parity.
