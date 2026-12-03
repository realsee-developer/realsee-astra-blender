# Download the case models and video

[简体中文](releases.md) | English

The [original case inputs](../data/README.md) are also available through Google Drive: 396 files, about 5.66 GiB. Use them to start your own reconstruction. The files below are the reconstructed models and video; their downloads are separate from the source data.

## Case files

Open the [artifacts folder on Google Drive](https://drive.google.com/drive/folders/1PGle9RD6GBL2o4sFgkNV1YobGJlqznhy) to download all five files, or select a filename below for an individual download.

| File | Size | Purpose |
|---|---:|---|
| [reconstruction_native.blend](https://drive.google.com/file/d/1JyFKeJIy5DCdDGdL0WhAM8c_82Hdz3tG/view) | 252 MB | Native space project with separate geometry, materials, packed textures, and a scan reference hidden by default |
| [reconstruction_roaming.blend](https://drive.google.com/file/d/1h7m7m34B03BkE_xNPDx3SgZjgfDTgqZ9/view) | 252 MB | Walkthrough project with its camera route and keyframes |
| [reconstruction_roaming.mp4](https://drive.google.com/file/d/1Uy_MnXQbn79EhB7bhS5V-7-RQAIzduc-/view) | 44 MB | An 85-second walkthrough at 24 fps, 1280×720 |
| [reconstruction_physics_v1.usdz](https://drive.google.com/file/d/1dgA8DB52J0xJCxZx5pEWX5FvvKoT9KX3/view) | 560 MB | First exchange-file version with rigid bodies, collisions, and material settings |
| [reconstruction_web.glb](https://drive.google.com/file/d/138sHbx0WKDW6GNAUdQAnkA1w3telYfcu/view) | 17.2 MB | Lightweight browser preview derived from the public USDZ, with ceilings hidden and geometry/textures compressed |

The homepage embeds the original tour, an interactive 3D model, and the walkthrough video. The GLB is a visual preview; use the Blender projects for component editing and the full USDZ for its authored physics data.

The total is approximately 1.13 GB. File sizes and SHA256 hashes are listed in [manifest.json](../artifacts/manifest.json) and [SHA256SUMS](../artifacts/SHA256SUMS).

## Downloading models and video

Save the selected files in the local project’s `artifacts/` directory. After downloading all five files, verify them from the repository root.

```sh
(cd artifacts && shasum -a 256 -c SHA256SUMS)
```

Then open `artifacts/reconstruction_native.blend` directly in Blender. Save your own edited versions under the local `output/` directory. USDZ dynamics require software that supports USD Physics; ordinary model viewers are mainly for viewing the geometry.

On-site QR codes have been removed from the public models. Paper and packaging retain their geometry, with the affected materials changed to solid colors. Scan textures containing QR codes have also been removed, while the hidden scan reference retains its geometry. The corresponding areas in the video are covered with local masks.

The public models include the remaining packed on-site textures and the hidden scan reference. The [original point clouds, panoramas, RAW, and other exports](../data/README.md) are shared as-is in `data/`, including on-site QR codes. The models and video above retain their existing redactions. See [data and licensing](data-and-license.en.md) for the scope of the materials.

## Updating files as a maintainer

Upload reviewed public copies to the corresponding Drive folder. Use Manage versions when replacing a file to preserve its link. Update the manifest and SHA-256 checksums in Git, and add a public link to both download tables for a new artifact. The website build needs only the web GLB and walkthrough MP4. See the [contributing guide](../CONTRIBUTING.en.md).
