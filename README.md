# EDF Technical Knowledge Wiki

An **unofficial, community-maintained technical reference** for **Earth Defense Force 4.1, EDF 5 and EDF 6**. This is a **public beta**: useful information is available now, while some native behavior and file formats remain unverified or incomplete.

**[Browse the wiki](https://bartey-repos.github.io/edf-technical-knowledge-wiki/)** · [All articles](https://bartey-repos.github.io/edf-technical-knowledge-wiki/all-articles.html) · [Materials Used / credits](https://bartey-repos.github.io/edf-technical-knowledge-wiki/materials-used.html)

## What's inside

- **595 directly linked technical articles**, with a searchable catalog and filters by game, topic and evidence type.
- Notes on file formats, runtime structures, memory/register maps, shaders, missions, collision, navigation, scripting and engine behavior.
- Explicit distinctions between observed behavior, source-based findings, examples and unresolved questions.

This reference is **not affiliated with or endorsed by** the game's developers or publishers. See [Materials Used](materials-used.html) for source and contributor acknowledgments. Linked research and third-party material are not automatically licensed for redistribution.

The [RC5 shader source expansion](articles/materials-&-shaders-reconciliation-edf6-shader-pipeline.html#edf6-shader-source-deep-audit-2026-11-28) inventories 169 named shader records, all 64 map-family entries, Field_Parallax, the AO compute workgroup sizes and the SunMaskTexture evidence boundary.

The [RC6 static CPU/render-path reconstruction](articles/materials-&-shaders-reconciliation-edf6-shader-pipeline.html#edf6-ao-cpu-dispatch-chain) now follows EDF6 screen-space AO through its half-resolution execution, conditional blur loop, final resource alias, <code>t9</code> binding and an executed deferred-combine dispatch. The [full 169-program color-DAG audit](articles/materials-&-shaders-reconciliation-edf6-shader-pipeline.html#edf6-map-whitening-expanded-dag-audit) also identifies the algebraic <code>b+f*(1−b)</code> form in 57 programs, including 26 <code>SND_MAP_*</code> variants. Original shader binaries and third-party add-on archives are not redistributed.

The [RC7 original-cave NAV and native EDF6 friend-spawn evidence](articles/edf41-edf5-edf6-native-low-high-nav-and-source-clearance.html#hornetcave-original-source-to-native-face-components-r145-r146-r239) reconciles the connected full MAD collision with 21 disconnected upward-source/native-HKT face components. Its [separate native CPU trace](articles/edf41-edf5-edf6-native-low-high-nav-and-source-clearance.html#edf6-createfriendsquad-native-layer22-ground-ray-r277-r306) covers scripted 1011/1012 layer-22 upward/downward position rays and the actual hit collector. This is static original-file research, not observed EDF6 NPC pathfinding or a safe-to-install conversion. See [source reconciliation status](RESEARCH_RECONCILIATION.md) for further evidence still awaiting careful article-level integration.

The [RC8 cross-project reconciliation](RELEASE_NOTES.md) brings the original EDF4.1 [147-mission route census](articles/missions-&-scripting-how-missions-events-and-rmpa-work.html#original-edf41-147-mission-route-graph-and-handle-census), original EDF6 [active-body collision-filter logic](articles/edf6-native-bullet-filters-stop-vs-hit-and-collision-layers.html#original-edf6-filter-initialization-and-live-recheck-r276) and [shapeKey/bodyID hit-record path](articles/edf6-havok-compressed-mesh-shape-keys-aabb-trees.html#original-edf6-query-aabb-key-to-hit-record-r312-r314) into the site. It also corrects [building debris class identification](articles/edf5-mapobject-damage-collapse-structure-and-grown-tree-fall.html#collapse-is-a-family-of-effects) using the newer Knowledge Hub comparison, and explains [why the R340 source builder is not an installable MissionBundle](articles/missions-&-scripting-edf-4-1-mission-bundles-and-friendly-gameplay-fidelity.html#source-only-original-mission-staging-and-the-direct-cpk-boundary). The [remaining changed/removed fact and crosswalk review](RESEARCH_RECONCILIATION.md#knowledge-hub-change-and-crosswalk-ledger--what-is-still-unqualified) is explicitly open.

**RC9 branch candidate — not yet on the live wiki:** the ongoing [Knowledge Hub semantic reconciliation](RESEARCH_RECONCILIATION.md) adds cross-generation [mission and pause signals](articles/missions-&-scripting-how-missions-events-and-rmpa-work.html#cross-generation-mission-game-state-and-pause-signals), [frame pacing and thread ownership](articles/performance-high-fps-presentation-vs-simulation-explained.html#cross-generation-loop-and-thread-ownership), [decal receiver/manager differences](articles/edf5-decals-blood-acid-marks-visibility-eviction-and-stacking.html#decals-across-three-edf-generations) and [online network contracts](articles/docs-networking.html#netcode-cross-generation-contracts). It also qualifies a withdrawn [Nephila DLC numerical assertion](articles/cross-game-conversion-edf41-queen-bee-nephila-needle-and-thread-spread.html#nephila-positional-and-named-parameters-are-not-interchangeable). These are source comparisons without new gameplay verification; publication to a review branch must not be confused with GitHub Pages deployment.

The continued branch review also adds [HUD view jobs, gauge layouts, split-screen input, text and world-to-screen projection](articles/kh-crosswalk-hud-power-gauge.html#cross-generation-hud-view-pipeline) plus [standard-Z depth precision, EDF6 far-pass and reversed-Z limitations](articles/docs-shaders.html#cross-generation-depth-buffers-projection-and-reversed-z), checked directly against the original 25 November Knowledge Hub export. The source does report an EDF6 harness split-screen gameplay observation; its EDF4.1/EDF5 homologs and the reversed-Z switch are not thereby established in gameplay.

For modders and conversion work, the new [three-generation live-object identity matrix](articles/docs-gameplay.html#cross-generation-live-object-identity) distinguishes RTTI class, SGO subtype, player/NPC link, team relation and actual displayed labels; the conflicting EDF5 SGO-name read remains expressly unverified.

The review branch now also differentiates [opaque deferred fog and local cubemap weather loading](articles/edf41-edf5-edf6-deferred-lighting-global-local-cubemaps.html#cross-generation-fog-and-local-cubemap-lifecycle), [spider-web head/node/segment collisions](articles/edf5-spider-web-bullet-rope-grab-and-physical-pull.html#web-head-nodes-and-segments-across-three-games), [per-generation crate object layout and pickup radius](articles/edf41-edf5-edf6-item-crate-accumulator-and-category-probabilities.html#crate-object-layout-and-actual-pickup-radius) and [network killer identity versus loot-spawn authority](articles/edf41-edf5-edf6-kill-merit-credit-and-callin-compression.html#online-kill-credit-does-not-own-loot-spawn). All four are Knowledge Hub source comparisons, not new game tests or live-site publications.

## Read locally

This is a static HTML/CSS/JavaScript site; no build step or backend is needed. Serve the repository directory over HTTP, for example:

```powershell
py -m http.server 8000
```

Then open `http://localhost:8000/`. Opening `index.html` directly as a `file://` URL may break JSON-backed search.

## Beta status and feedback

The site is an evolving reference, **not** a claim that all EDF engine behavior has been independently verified in-game. See [beta notes](RELEASE_NOTES.md) and the [test checklist](BETA_SMOKE_CHECKLIST.md) for RC7/RC6/RC5 evidence, earlier corrections and test limits. The [EDF6 shader reconciliation](articles/materials-&-shaders-reconciliation-edf6-shader-pipeline.html#shader-family-reconciliation-2026-11-28) resolves FieldRender's normal X as **R×A**, not obsolete R×B; separately documents MDB Tree/Field_Basic formulas and [seven AO-related DXBC programs](articles/materials-&-shaders-reconciliation-edf6-shader-pipeline.html#ao-native-compute-resource-inventory). The newer RC6 CPU trace establishes the specific AO→<code>t9</code>→deferred-combine connection without claiming live pixel parity. Corrections and reproducible findings are welcome through [GitHub Issues](https://github.com/BarteY-repos/edf-technical-knowledge-wiki/issues).

**License:** No project license has been selected or granted at this time. Please do not assume permission to reuse this repository's content or any credited third-party material.
