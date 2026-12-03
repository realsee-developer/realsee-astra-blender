# 下载案例模型与视频

简体中文 | [English](releases.en.md)

[案例原始数据](../data/README.zh-CN.md)也已通过 Google Drive 提供，共 396 个文件，约 5.66 GiB，可以用来开始自己的重建。下方列出的是重建后的模型与视频，与原始资料分开下载。

## 案例文件

打开 [Google Drive 成品文件夹](https://drive.google.com/drive/folders/1PGle9RD6GBL2o4sFgkNV1YobGJlqznhy) 下载全部成品，或点击下表中的文件名单独下载。

| 文件 | 大小 | 用途 |
|---|---:|---|
| [reconstruction_native.blend](https://drive.google.com/file/d/1JyFKeJIy5DCdDGdL0WhAM8c_82Hdz3tG/view) | 252 MB | 原生空间工程，包含独立几何、材质、打包贴图和默认隐藏的扫描参考 |
| [reconstruction_roaming.blend](https://drive.google.com/file/d/1h7m7m34B03BkE_xNPDx3SgZjgfDTgqZ9/view) | 252 MB | 保留相机路线与关键帧的漫游工程 |
| [reconstruction_roaming.mp4](https://drive.google.com/file/d/1Uy_MnXQbn79EhB7bhS5V-7-RQAIzduc-/view) | 44 MB | 85 秒、24 fps、1280×720 的空间漫游 |
| [reconstruction_physics_v1.usdz](https://drive.google.com/file/d/1dgA8DB52J0xJCxZx5pEWX5FvvKoT9KX3/view) | 560 MB | 带刚体、碰撞和材质设置的交换文件首版 |
| [reconstruction_web.glb](https://drive.google.com/file/d/138sHbx0WKDW6GNAUdQAnkA1w3telYfcu/view) | 17.2 MB | 从公开 USDZ 生成的轻量网页预览，隐藏顶面，压缩几何与贴图 |

网页首页可直接浏览原始实景、旋转三维模型并播放漫游视频。GLB 只用于浏览展示；编辑组件请使用 Blender 工程，物理数据保留在完整 USDZ 中。

合计约 1.13 GB。文件大小和 SHA256 见 [manifest.json](../artifacts/manifest.json) 与 [SHA256SUMS](../artifacts/SHA256SUMS)。

## 下载模型与视频

将选中的文件放入本地项目的 `artifacts/`。下载全部五个文件后，可在仓库根目录运行以下命令校验。

```sh
(cd artifacts && shasum -a 256 -c SHA256SUMS)
```

完成后直接用 Blender 打开 `artifacts/reconstruction_native.blend`。继续加工时，把新版本保存到本地 `output/`。USDZ 的动力学需要支持 USD Physics 的软件，普通模型查看器主要用于看模型。

公开模型已去除现场二维码：纸张和包装保留几何，相关材质改为纯色；包含二维码的部分扫描贴图也已移除，隐藏扫描参考保留几何。视频使用局部遮罩处理对应区域。

公开模型包含其余随工程打包的现场纹理及隐藏扫描参考。[原始点云、全景、RAW 和其他导出资料](../data/README.zh-CN.md)已在 `data/` 中按原样公开，包含现场二维码；上述模型与视频保留已有去码处理。素材范围见[数据与许可](data-and-license.md)。

## 维护者更新文件

将审查过的公开副本上传到对应的 Drive 文件夹。替换文件时使用“管理版本”保留原链接，更新仓库中的清单和 SHA-256 校验和。新增成品时，在中英文下载表中添加公开链接。网站构建只需网页 GLB 和漫游 MP4，见[贡献指南](../CONTRIBUTING.md)。
