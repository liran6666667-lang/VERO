# VERO 3.0

**Apple 芯片 Mac 版** 使用同一套 3.0 界面和粒子强度条，通过本地 Core ML 引擎修复图片。
安装、测试与重新构建请参阅 [macOS 说明](macOS/README.md)。

## Windows 版

VERO 是面向 Windows 10/11 的本地 AI 图片修复与画质增强软件。图片不会上传到
云端，推理使用本机 CPU、DirectML 或 ONNX Runtime 后端。

## 功能

- 通用增强、动漫增强、轻量放大、去噪、JPEG 压缩伪影修复
- GFPGAN 人像修复与 CodeFormer 人像修复 Pro
- 1x、2x、3x、4x 输出，按原始格式自动选择输出格式
- 单图修复、前后对比、裁剪、旋转、镜像、恢复原图
- 动态分块、显存优化、CPU/DirectML 自动回退
- Apple 风格浅色/深色界面，支持键盘导航

## 快速开始

要求：Windows 10/11 64 位、Python 3.10 或更高版本。

1. 双击 `setup.bat` 创建 `.venv` 并安装运行依赖。
2. 按照 [MODELS.md](MODELS.md) 将 ONNX 模型放入 `models/`。
3. 双击 `run.bat` 启动 VERO。

也可以在 PowerShell 中手动运行：

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m app.main
```

## 模型文件

模型权重不包含在 Git 仓库中，原因包括 GitHub 单文件大小限制，以及 GFPGAN、
CodeFormer、SCRFD 等上游权重的独立许可限制。

需要的文件名和 SHA256 校验值见 [MODELS.md](MODELS.md)。模型准备完成后运行：

```powershell
.\.venv\Scripts\python.exe tests\verify_models.py
```

## 测试

```powershell
.\.venv\Scripts\python.exe tests\test_engine.py
.\.venv\Scripts\python.exe tests\smoke_ui.py
```

## 构建 Windows 安装包

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
.\.venv\Scripts\pyinstaller.exe --clean --noconfirm VERO.spec
& "C:\Program Files (x86)\NSIS\makensis.exe" build\installer.nsi
```

安装器输出为 `out\VERO_3.0.exe`。NSIS 需要单独安装；`VERO.spec` 会包含
`models/*.onnx` 和 `app/assets/`。

## 目录结构

- `app/hardware.py`：硬件检测与后端选择
- `app/models.py`：模型目录与就绪检查
- `app/engine.py`：分块、重叠和强度融合的 ONNX 推理
- `app/face_engine.py`：SCRFD 检测、五点对齐、GFPGAN/CodeFormer
- `app/pipeline.py`：图片读写、EXIF/ICC 保留、安全输出
- `app/worker.py`：后台任务、进度和取消
- `app/ui.py`：PySide6 主界面
- `scripts/convert.py`：Real-ESRGAN、KAIR UNetRes、SCUNet ONNX 转换
- `tests/`：引擎、模型和 UI 冒烟测试
- `build/installer.nsi`：NSIS 安装器脚本

## 上传到 GitHub

仓库根目录已经包含 `.gitignore`，不会提交 `.venv`、构建产物、日志、模型文件和
转换检查点。模型可以通过 GitHub Releases 或 Git LFS 单独分发，但必须先确认
每个上游模型的许可证是否允许再分发。

## 许可证

VERO 源代码使用 MIT License，见 [LICENSE](LICENSE)。依赖和模型权重不自动继承
该许可证，详情见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

开发者：吟年
