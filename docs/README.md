# 示例学习资料

- [ESP-TFLite-Micro 上手路线](esp-tflite-micro-quickstart.html)：示例选择、环境准备及运行路线。
- [Hello World 示例怎么玩](hello-world-beginner.html)：正弦模型示例入门。
- [模型查看与上游训练资料](model-inspection/README.md)：四个部署模型、结构与量化信息、Netron 查看方法及上游参考。

HTML 页面可下载后直接用浏览器打开，不需要构建网站。
`model-inspection/upstream_reference/` 保留下载时的上游参考快照，来源与校验值见 `model-inspection/upstream-sources.json`；它们不是本仓库新增的训练实现。

## 本分支的演示模式

- `micro_speech` 轮流读取内置的 yes、no、noise、silence WAV，并打印每次预测及分数。
- `person_detection` 在 `esp_main.h` 中手动启用 `CLI_ONLY_INFERENCE`，跳过摄像头和显示路径。需要摄像头时移除该手动定义，以恢复原有的条件选择。

这些模式适合不接麦克风或摄像头时验证板端推理。训练资料中的历史版本限制请见模型查看文档。
