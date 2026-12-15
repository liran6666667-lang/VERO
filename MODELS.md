# VERO model files

The source code is distributed under MIT. Model weights are not covered by
that license and are intentionally excluded from this repository.

GitHub has a 100 MiB per-file limit, and several models exceed it. Publish the
ONNX files as GitHub Release assets or with Git LFS only after checking each
upstream license.

## Required layout

Place the files below in the repository's `models/` directory:

| File | Bytes | SHA256 |
| --- | ---: | --- |
| `realesrgan-x4plus.onnx` | 67,028,938 | `9C12A14C9BF5B2CDCEDA4449B0C7AC5F295B358FD6985FAA2D26D2A53DF56F12` |
| `realesrgan-anime.onnx` | 17,934,291 | `7647BF5AF0E938B9EF1FA76F967F58BD4D0193CFD4069B5BB17DC4B41467A98C` |
| `realesrgan-x2plus.onnx` | 67,049,676 | `7ED34BBD25764A1EC1C52F494A3CB5CD836D964C86BA8074EBF8F0719E596E51` |
| `drunet-color.onnx` | 130,594,779 | `4733A01FBC21AFF72F373FE634D020D67B51B609E67E73F66293445A435B9F15` |
| `scunet-real.onnx` | 100,503,368 | `BB9FD79D472E5951DAC91DFF1BF16141CD1F23E08629CA700A109C721A66FDEA` |
| `face_det_10g.onnx` | 16,273,449 | `2112D066C1DCE6CC648670E69CF90561B9287BB1945153F3B461A487131255B9` |
| `gfpgan.onnx` | 340,256,690 | `6548E54CBCF248AF385248F0C1193B359C37A0F98B836282B09CF48AF4FD2B73` |
| `codeformer.onnx` | 376,821,950 | `91E7E881C5001FEA4A535E8F96EAEAA672D30C963A678A3E27F0429A6620F57A` |

After adding the files, run:

```powershell
.venv\Scripts\python.exe tests\verify_models.py
```

## Sources and licenses

| Model family | Official source | Distribution note |
| --- | --- | --- |
| Real-ESRGAN x4plus, anime 6B, x2plus | https://github.com/xinntao/Real-ESRGAN | BSD-3-Clause |
| DRUNet color and JPEG | https://github.com/cszn/KAIR | MIT |
| SCUNet real-world denoising | https://github.com/cszn/SCUNet | Apache-2.0 |
| GFPGAN | https://github.com/TencentARC/GFPGAN | Official weights are restricted to non-commercial research use |
| CodeFormer | https://github.com/sczhou/CodeFormer | Official weights are restricted to non-commercial research use |
| SCRFD `face_det_10g` | https://github.com/deepinsight/insightface | Follow the upstream model-zoo license; commonly non-commercial research |

The included `scripts/convert.py` supports the Real-ESRGAN, KAIR UNetRes and
SCUNet conversion paths used by this project. GFPGAN, CodeFormer and SCRFD ONNX
exports must be produced with their upstream export tooling or obtained from
the model publisher, subject to the applicable license.
