# 其他库设计笔记（未实现）

> 迁移自原 `Library/LUTs/LUTs.py`、`Library/Zoom/zoom.py`、`Library/AudioFX/__init__.py`
> （纯注释占位文件，未实现注册表）。日后如需落地，按 motion_graphics / transitions
> 的注册表模式在 `library/` 下新建对应子包即可。

## LUTs（滤镜效果 / 镜头变焦）

待实现：色彩 LUT（Look-Up Table）滤镜，用于统一画面色调或模拟胶片质感。

## Zoom（缩放效果 / 镜头变焦）

待实现：缓动缩放（push in / pull out）、聚焦缩放等镜头变焦动效。

## AudioFX（音频特效）

待实现：音效叠加（参考 `res/sfx/`、`res/bgm/` 资源），如转场音效、BGM 混音等。
