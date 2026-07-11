# 转场效果设计笔记

> 迁移自原 `Library/Transitions/transitions.py`（纯注释设计笔记，无 TEMPLATE，不参与注册）。

1. **Anticipation Zoom（蓄力缩放 / 预备动势缩放）**
   - Outgoing clip winds back then punches forward with a directional stretch blur as the incoming clip eases in from a zoomed-out scale.
   - 出点片段先向后回卷，再向前猛冲，同时带有方向性拉伸模糊；入点片段则从缩小状态缓入。

2. **Clean Line Wipe（硬边线划像 / 线性划像）**
   - A clean directional wipe with a thin sweeping line dividing the outgoing and incoming clips.
   - 干净的方向性划像，一条细扫线将出点片段与入点片段分隔开。

3. **Cross Dissolve（交叉溶解）**
   - Smoothly blends the outgoing clip into the incoming clip with an adjustable easing curve.
   - 通过可调整的缓动曲线，将出点片段平滑地混合到入点片段中。

4. **Dip to Black（渐隐至黑 / 闪黑）**
   - Fades the outgoing clip to black, holds, then fades up the incoming clip.
   - 将出点片段渐变为黑色，保持片刻，然后渐显入点片段。

5. **Flash（闪白 / 闪光转场）**
   - Flashes to a solid color at the midpoint with an overexposure bloom, switching from the outgoing to incoming clip behind the flash.
   - 在转场中点处闪白（或闪至纯色），并伴有过曝辉光效果；闪光期间，从出点片段切换至入点片段。

6. **Impact Shake（冲击抖动 / 震动撞击）**
   - Punches in with a shake, RGB split and flash at the cut point, simulating a physical impact or beat hit.
   - 在剪切点处带有抖动、RGB 分离和闪白效果，模拟物理冲击或节拍撞击感。

7. **Luma Blend（亮度混合）**
   - Luminance-based blend that crossfades clips while boosting bright areas, morphing between screen and additive blending.
   - 基于亮度的混合方式，在淡入淡出剪辑的同时增强明亮区域，并融合了「屏幕」（滤色）与「叠加」两种混合模式。

8. **Organic Light Dissolve（有机光解 / 质感光晕溶解）**
   - Dissolves the outgoing clip through an organic fbm-noise blob edge with a glowing burn-up rim revealing the incoming clip.
   - 通过有机的 fbm 噪声团块边缘溶解出点片段，并带有发光的灼烧边缘，显现出入点片段。

9. **Page Curl（页面卷曲 / 翻页）**
   - The outgoing clip peels and curls away like a turning page, revealing the incoming clip with paper grain, shadows and a glossy specular edge.
   - 出点片段像翻页一样剥落卷起，露出入点片段，同时带有纸张纹理、阴影和光泽的镜面边缘。

10. **Rack Focus（焦点变换 / 变焦虚化）**
    - Defocuses the outgoing clip into a soft bokeh blur, then refocuses to reveal the incoming clip with chromatic aberration and veiling glare.
    - 将出点片段散焦为柔和的虚化光斑（散景），再重新对焦显现入点片段，并伴有色差和眩光。

11. **Soft Wipe（羽化划像 / 柔边划像）**
    - Outgoing clip wipes off horizontally with a feathered, soft edge and a subtle parallax shift as the incoming clip slides in.
    - 出点片段水平划出，带有羽化的柔和边缘和微妙的视差偏移，同时入点片段滑入。

12. **Whip Pan（甩镜头 / 快速摇镜）**
    - Simulates a fast camera whip pan: clip A smears out to one side with motion blur while clip B whips in from the other and settles with an elastic overshoot.
    - 模拟快速摄影机甩拍（whip pan）：剪辑 A 带运动模糊甩向一侧，剪辑 B 从另一侧甩入，并以弹性过冲效果稳定下来。
