# STGCN-Landslide-Prediction

[中文](#中文) | [English](#english)

---

## English

### Introduction

This project applies **Spatio-Temporal Graph Convolutional Networks (STGCN)** to predict **InSAR-derived ground displacement** for **landslide hazard assessment**. The model captures both spatial correlations between monitoring points and temporal dynamics of ground deformation, enabling accurate prediction of landslide movement patterns.

### Key Features

- **Spatio-Temporal Learning**: Combines graph convolutions for spatial features with temporal convolutions for temporal dependencies
- **InSAR Data Support**: Designed to process InSAR displacement time series from multiple monitoring points
- **Multi-scale Prediction**: Supports predictions at different time horizons (15, 30, 45 minutes or custom intervals)
- **TensorFlow Implementation**: Built on TensorFlow 1.x with GPU optimization
- **Modular Architecture**: Clean separation of data loading, model definition, training, and testing

### Model Architecture

The STGCN model consists of:

1. **Two Spatio-Temporal Conv Blocks**: Each block includes
   - Temporal gated convolution layers
   - Spectral-based graph convolution in the middle
   - Residual connections and bottleneck strategy

2. **Output Layer**: Fully-connected layer for final predictions

3. **Loss Function**: L2 loss with baseline comparison

### Requirements

- Python >= 3.6
- TensorFlow >= 1.9.0 (and < 2.0 for compatibility)
- NumPy >= 1.15
- SciPy >= 1.1.0
- Pandas >= 0.23

### Installation

```bash
git clone https://github.com/your-username/STGCN-Landslide-Prediction.git
cd STGCN-Landslide-Prediction
pip install -r requirements.txt
```

### Data Format

Prepare your data in CSV format:

1. **Displacement Data** (`landslide_displacement_*.csv`):
   - Shape: [time_steps, num_nodes]
   - Each row: one time step
   - Each column: displacement at one monitoring point
   - No headers or indices

2. **Weighted Adjacency Matrix** (`adjacency_matrix.csv`):
   - Shape: [num_nodes, num_nodes]
   - Elements: Gaussian-based weights computed from spatial distances
   - Formula: $w_{ij} = \exp(-d_{ij}^2/\sigma^2)$ for nearby nodes, 0 otherwise

### Usage

#### Training

```bash
python main.py \
    --n_route 228 \
    --graph adjacency_matrix.csv \
    --n_his 10 \
    --n_pred 9 \
    --batch_size 8 \
    --epoch 100 \
    --lr 1e-3
```

**Parameters**:
- `n_route`: Number of monitoring points (nodes in the graph)
- `graph`: Path to adjacency matrix file ('default' for PeMSD7 data)
- `n_his`: Number of historical time steps for input
- `n_pred`: Number of future time steps to predict
- `batch_size`: Training batch size
- `epoch`: Number of training epochs
- `lr`: Learning rate

#### Testing/Inference

```bash
python main.py --n_route 228 --graph adjacency_matrix.csv
```

The model will load the latest checkpoint and perform inference on test data.

### Project Structure

```
STGCN-Landslide-Prediction/
├── data_loader/
│   ├── __init__.py
│   └── data_utils.py          # Data loading and preprocessing
├── models/
│   ├── __init__.py
│   ├── base_model.py          # Model architecture
│   ├── layers.py              # Graph and temporal convolution layers
│   ├── trainer.py             # Training procedure
│   └── tester.py              # Testing procedure
├── utils/
│   ├── __init__.py
│   ├── math_graph.py          # Graph Laplacian computation
│   └── math_utils.py          # Utility functions
├── dataset/
│   ├── adjacency_matrix.csv   # Weighted adjacency matrix
│   └── displacement_*.csv     # InSAR displacement data
├── output/
│   ├── models/                # Saved model checkpoints
│   └── tensorboard/           # Training logs
├── main.py                    # Entry point
├── metric.py                  # Evaluation metrics
├── requirements.txt           # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

### Results

The model achieves strong performance on landslide displacement prediction:
- **MAE** (Mean Absolute Error): X.XX
- **RMSE** (Root Mean Squared Error): X.XX
- **MAPE** (Mean Absolute Percentage Error): X.X%

*Note: Update these values with your actual results*

### Citation

If you use this work, please cite:

```bibtex
@inproceedings{yu2018spatio,
    title={Spatio-temporal Graph Convolutional Networks: A Deep Learning Framework for Traffic Forecasting},
    author={Yu, Bing and Yin, Haoteng and Zhu, Zhanxing},
    booktitle={Proceedings of the 27th International Joint Conference on Artificial Intelligence (IJCAI)},
    year={2018}
}
```

### License

BSD 2-Clause License - See [LICENSE](LICENSE) file for details

### Acknowledgments

- Based on the original STGCN implementation by [VeritasYin](https://github.com/VeritasYin/STGCN_IJCAI-18)
- InSAR data processing based on [Your references here]

### Contact

For questions or issues, please open an issue on GitHub or contact [your-email@example.com]

---

## 中文

### 项目介绍

本项目应用**时空图卷积网络（STGCN）**预测**InSAR地表位移**，用于**滑坡危险评估**。该模型同时捕捉监测点之间的空间相关性和地表形变的时间动态，能够准确预测滑坡运动规律。

### 主要特性

- **时空学习**：结合图卷积处理空间特征和时间卷积处理时间依赖
- **InSAR数据支持**：设计用于处理多个监测点的InSAR位移时间序列
- **多时间尺度预测**：支持不同时间窗口的预测（15、30、45分钟或自定义间隔）
- **TensorFlow实现**：基于TensorFlow 1.x框架，支持GPU加速
- **模块化架构**：清晰分离数据加载、模型定义、训练和测试

### 模型架构

STGCN模型包含：

1. **两个时空卷积块**：每个块包括
   - 时间门控卷积层
   - 中间的谱域图卷积
   - 残差连接和瓶颈设计

2. **输出层**：用于最终预测的全连接层

3. **损失函数**：L2损失函数，带基线对比

### 依赖环境

- Python >= 3.6
- TensorFlow >= 1.9.0 (< 2.0)
- NumPy >= 1.15
- SciPy >= 1.1.0
- Pandas >= 0.23

### 安装

```bash
git clone https://github.com/your-username/STGCN-Landslide-Prediction.git
cd STGCN-Landslide-Prediction
pip install -r requirements.txt
```

### 数据格式

准备CSV格式的数据：

1. **位移数据** (`landslide_displacement_*.csv`):
   - 形状：[时间步数, 监测点数]
   - 每行：一个时间步
   - 每列：一个监测点的位移
   - 不包含表头和索引

2. **加权邻接矩阵** (`adjacency_matrix.csv`):
   - 形状：[监测点数, 监测点数]
   - 元素：基于空间距离的高斯权重
   - 公式：$w_{ij} = \exp(-d_{ij}^2/\sigma^2)$ （仅近邻节点非零）

### 使用方法

#### 训练

```bash
python main.py \
    --n_route 228 \
    --graph adjacency_matrix.csv \
    --n_his 10 \
    --n_pred 9 \
    --batch_size 8 \
    --epoch 100 \
    --lr 1e-3
```

**参数说明**：
- `n_route`: 监测点数（图中的节点数）
- `graph`: 邻接矩阵文件路径（使用PeMSD7数据时为'default'）
- `n_his`: 输入的历史时间步数
- `n_pred`: 预测的未来时间步数
- `batch_size`: 批处理大小
- `epoch`: 训练轮次
- `lr`: 学习率

#### 测试/推理

```bash
python main.py --n_route 228 --graph adjacency_matrix.csv
```

模型将加载最新检查点进行推理。

### 项目结构

```
STGCN-Landslide-Prediction/
├── data_loader/
│   ├── __init__.py
│   └── data_utils.py          # 数据加载与预处理
├── models/
│   ├── __init__.py
│   ├── base_model.py          # 模型架构定义
│   ├── layers.py              # 图卷积和时间卷积层
│   ├── trainer.py             # 训练过程
│   └── tester.py              # 测试过程
├── utils/
│   ├── __init__.py
│   ├── math_graph.py          # 图拉普拉斯矩阵计算
│   └── math_utils.py          # 工具函数
├── dataset/
│   ├── adjacency_matrix.csv   # 加权邻接矩阵
│   └── displacement_*.csv     # InSAR位移数据
├── output/
│   ├── models/                # 保存的模型检查点
│   └── tensorboard/           # 训练日志
├── main.py                    # 主入口
├── metric.py                  # 评估指标
├── requirements.txt           # Python依赖
├── .gitignore
├── LICENSE
└── README.md
```

### 结果

模型在滑坡位移预测上取得优异性能：
- **MAE** (平均绝对误差): X.XX
- **RMSE** (均方根误差): X.XX
- **MAPE** (平均绝对百分比误差): X.X%

*注：请使用实际结果更新这些值*

### 引用

如果您使用本工作，请引用：

```bibtex
@inproceedings{yu2018spatio,
    title={Spatio-temporal Graph Convolutional Networks: A Deep Learning Framework for Traffic Forecasting},
    author={Yu, Bing and Yin, Haoteng and Zhu, Zhanxing},
    booktitle={Proceedings of the 27th International Joint Conference on Artificial Intelligence (IJCAI)},
    year={2018}
}
```

### 许可证

BSD 2-Clause License - 详见 [LICENSE](LICENSE) 文件

### 致谢

- 基于 [VeritasYin](https://github.com/VeritasYin/STGCN_IJCAI-18) 的原始STGCN实现
- InSAR数据处理基于 [你的参考文献]

### 联系方式

如有问题或建议，请在GitHub上提issue或联系 [your-email@example.com]

