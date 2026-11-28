# Lunelle · 动作与播放

当前仅保留经典形态，包含呼吸、眨眼、歪头、点头、挥手、拎起与落地、附近散步、面板陪伴八类动作。

- 左键随机回应前五项；按住拖动触发拎起，松手后回坐。
- 空闲 15–25 秒后自动散步约 8–15 秒，展开面板或设置时暂停。
- 右键展开面板陪伴；设置中的交互页可逐项预览。
- 经典侧面散步使用 `assets/characters/classic/shared-walk/walk.webp`，72 帧、每帧 20ms、每轮 1.44 秒。
- `ui/walk-timeline.js` 管理时间与移动距离推进，`ui/pet-walk.js` 完整帧解码，缓存最多八帧。
- 躯干高度采用循环平滑；脚踝保留原轨迹，由膝盖弯曲吸收落脚高度差。
- 其他动作由 `ui/pet-puppet.js`、`ui/pet-animation.js` 和 `ui/pet-companion.js` 实现。

源素材与锚点位于 `docs/design/classic-side-walk/`，动作数据为 `docs/design/shared-walk-cycle.npz`，通过 `scripts/export-classic-shared-walk.py` 导出。素材权利见 [ASSETS.md](../ASSETS.md)。
