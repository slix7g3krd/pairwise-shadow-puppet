# pairwise-shadow-puppet

## 领域

游戏、图形与多媒体

## 主题

皮影戏的分层透射与戏台布纹

## 说明

分层透射按厚度积分、关节层深度按姿态重算、阴影图集分配确定。

初始状态下 `graphics/shadowpuppet.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
