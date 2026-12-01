# 在 PC 查看当前板端模型和上游训练资料

## 当前板端模型：已从源码数组无损提取

| 文件 | 大小 | 输入 | 输出 |
|---|---:|---|---|
| hello_world_int8.tflite | 2488 字节 | INT8 [1,1] | INT8 [1,1] |
| micro_speech_int8.tflite | 18800 字节 | INT8 [1,1960] | INT8 [1,4] |
| person_detection_int8.tflite | 300568 字节 | INT8 [1,96,96,1] | INT8 [1,2] |
| audio_preprocessor_int8.tflite | 8772 字节 | INT16 [1,480] | INT8 [40] |

已核对源码声明长度、TFL3 文件标记，并使用 TFLite FlatBuffer schema 读取输入输出和全部算子。来源及 SHA256 见 extracted-models.json，结构和量化参数见 model-summary.json。

Hello World 结构为 1 → 全连接16+ReLU → 全连接16+ReLU → 全连接1。
Micro Speech 分类图为 Reshape → DepthwiseConv2D → FullyConnected → Softmax。
音频预处理图包含 SignalWindow、SignalRfft、SignalFilterBank 等信号处理自定义算子；它是处理流程的模型表示，不是另一个需要用分类标签训练的分类器。

## Netron 查看

在仓库根目录执行以下命令安装查看器并启动（依赖目录不纳入版本控制）：

```bash
cd docs/model-inspection
python3 -m pip install --target python_deps netron==9.3.7
python3 view_models.py
```

然后访问：

- http://127.0.0.1:18080 — Hello World
- http://127.0.0.1:18081 — Micro Speech 分类
- http://127.0.0.1:18082 — Person Detection
- http://127.0.0.1:18083 — 音频预处理

脚本在此目录内，依赖需按上述命令安装。按 Ctrl+C 停止。若端口被占用，请先关闭之前启动的同一查看服务。
Netron 用于查看图和参数，不会训练或执行模型。无需为了查看模型安装 TensorFlow。
这些地址对应当前 Linux 主机；在另一台电脑查看时，可以复制 tflite 文件并用 Netron 桌面应用或 https://netron.app 打开。

## 训练资料：上游参考，未运行训练

下载时间：2026-11-27。下载 URL 与 SHA256 记录在 upstream-sources.json。

- upstream_reference/hello_world/train.py：生成正弦训练数据、定义 Keras 网络、训练并导出浮点模型。
- upstream_reference/hello_world/quantization/ptq.py：代表性数据校准与 INT8 转换。
- upstream_reference/micro_speech/train/train_micro_speech_model.ipynb：关键词训练 Notebook。
- upstream_reference/micro_speech/train/README.md：Speech Commands 数据集、特征与训练说明。
- upstream_reference/micro_speech/audio_preprocessor.py：音频预处理图的构建代码，需要完整上游信号处理依赖。
- upstream_reference/person_detection/training_a_model.md：Visual Wake Words、MobileNet V1 0.25 与训练命令，依赖额外的 tensorflow/models 仓库。

### 必须区分版本与模型来源

1. 当前两个语音模型与下载的上游 .tflite 逐字节一致。
2. 当前 Hello World 模型为 2488 字节，而最新上游 INT8 文件为 2704 字节；上游训练资料作为参考，不宣称可复现此仓库中的相同权重。
3. 最新上游 Hello World 的 train.py 保存 model.keras，但 ptq.py 使用 from_saved_model；两者不能直接串接。正式训练时需统一保存/加载方式及 TensorFlow/Keras 版本。
4. Micro Speech 和 Person Detection 教程含旧版 TensorFlow 训练流程；不能默认适配当前 Python/TensorFlow。
5. 另下载了官方旧 Micro Speech 模型包中的 model.pb 和 model.tflite，位于 upstream_reference/micro_speech/archive。该包 .tflite 为 18288 字节，与当前 18800 字节模型不同，不应作为当前模型的精确训练检查点。
6. 官方 Person Detection 旧压缩包仅含 C 数据数组和测试图，本次记录了文件清单，没有从中找到训练检查点。

量化 .tflite 无法还原量化前精确浮点权重、优化器状态、训练数据及损失曲线。Netron 查看部署模型与恢复完整训练工程是两件事。

当前未安装训练用 TensorFlow 环境、未下载大型数据集、未执行训练。建议先阅读 Hello World 的 get_data/create_model/train_model，再搭建隔离环境跑通训练和量化。
