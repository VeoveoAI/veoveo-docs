# Pictures and source models for the first Go2 mission

The November 22 mission retained a JSON report, a native Axionomy snapshot
and a worker log. Its headless worker stepped physics with rendering disabled.
It saved neither camera frames nor a continuous pose trajectory. These five
private Veoveo Artifacts were prepared after the run. Each identifies the
source report and input revisions. The owner's grant downloaded every
Artifact and verified its bytes against the local SHA-256.
[Original mission and controller evidence](2026-11-22-go2-inspection-release.md)

| Open in Veoveo | What it shows |
|---|---|
| [Go2 in the 3D viewer](https://veoveo.bioma.ai/view/artifact/01a20973-2376-78a2-83a0-7cea133cfee1/go2-robot.usdz) | A self-contained static USDZ assembled from the pinned URDF and seven meshes. It uses the robot configuration's nominal joint angles. Chrome displayed the standing four-legged robot in free orbit. |
| [Go2 thumbnail](https://veoveo.bioma.ai/view/artifact/01a20971-9cfb-7e13-bb20-25ea9693ca5b/go2-model.png) | An 1800 × 1350 SceneKit render of the same mesh sources in an illustrative standing pose. The original URDF returned no image from the native thumbnail service. |
| [Measured mission stops](https://veoveo.bioma.ai/view/artifact/01a2096a-b68d-7802-bf3a-f0fbdaacbc2f/mission-observations.png) | Target and observed XY positions, 0.30 m acceptance radii, stop order and physics steps for A, B and dock. Each point comes from the original report. |
| [Inspection environment](https://veoveo.bioma.ai/view/artifact/01a2096a-c513-74d1-b385-1665e7faabe4/inspection-environment.usda) | One flattened USD stage retaining the floor, team material override and A/B/dock transforms. Chrome rendered the floor. The waypoints are transforms, and Isaac Lab spawns the robot separately. |
| [Original robot source bundle](https://veoveo.bioma.ai/view/artifact/01a2096c-28b6-7c90-b6e5-486ee9389e61/go2-description.zip) | The unchanged 27,492-byte URDF, all seven COLLADA meshes and both licenses. All ten source files match their individual hashes in the qualified run. |

The original project stage opened in the Hub viewer, which reported an unresolved
linked warehouse sublayer. The portable stage was flattened with OpenUSD from
the exact three authored layers after verifying each layer's hash. The standalone
USDZ contains one binary USD file, has no external mesh dependencies and passed
native USD and ARKit validation. The model illustration and stop plot have
separate provenance. Only the stop plot contains measured mission poses.
[Pinned original project USD](https://veoveo.bioma.ai/view/lore/c73f861c4f9c928fb9d7a53eaa5d9f20/@37d9b031ec6d3b15d1db48ee7083a9f47e86ef3e9f86dafd3b0b3d2433c84e19/scene.usda)
· [Pinned original URDF](https://veoveo.bioma.ai/view/lore/11f87ec3020fba766819ac5e44e1f8e8/@b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e/robots/unitree/go2_description/urdf/go2_description.urdf)
