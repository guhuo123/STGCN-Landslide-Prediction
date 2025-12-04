# Quick Start Guide / 快速入门指南

## English

### Prerequisites

- Python 3.7+
- CUDA 10.0+ (for GPU support)
- cuDNN 7.5+
- Conda (recommended)

### 1. Environment Setup

```bash
# Clone the repository
git clone https://github.com/your-username/STGCN-Landslide-Prediction.git
cd STGCN-Landslide-Prediction

# Create and activate conda environment
conda create -n stgcn python=3.7
conda activate stgcn

# Install dependencies
pip install -r requirements.txt
```

### 2. Prepare Your Data

Create your dataset following this structure:

```
dataset/
├── landslide_displacement.csv    # [time_steps, num_nodes]
└── adjacency_matrix.csv          # [num_nodes, num_nodes]
```

**Data Format Requirements:**

- **Displacement data**: No header, no index. Shape [time_steps × num_monitoring_points]
- **Adjacency matrix**: Symmetric, no header. Values between 0-1 (normalized weights)

### 3. Update Configuration

Edit `main.py` parameters:

```python
parser.add_argument('--n_route', type=int, default=5241)      # Your number of nodes
parser.add_argument('--graph', type=str, default='adjacency_matrix.csv')
parser.add_argument('--n_his', type=int, default=10)          # Historical steps
parser.add_argument('--n_pred', type=int, default=9)          # Prediction steps
parser.add_argument('--batch_size', type=int, default=8)
parser.add_argument('--epoch', type=int, default=100)
parser.add_argument('--lr', type=float, default=1e-3)
```

### 4. Train the Model

```bash
python main.py --n_route 228 --graph adjacency_matrix.csv --epoch 50
```

Models will be saved in `output/models/` every 10 epochs.

### 5. Test/Inference

```bash
python main.py --n_route 228 --graph adjacency_matrix.csv
```

Results will be printed and can be saved in `output/` directory.

### Monitoring Training

View TensorBoard logs:

```bash
tensorboard --logdir=output/tensorboard
```

---

## 中文

### 环境要求

- Python 3.7+
- CUDA 10.0+ (GPU支持)
- cuDNN 7.5+
- Conda（推荐）

### 1. 环境配置

```bash
# 克隆仓库
git clone https://github.com/your-username/STGCN-Landslide-Prediction.git
cd STGCN-Landslide-Prediction

# 创建并激活conda环境
conda create -n stgcn python=3.7
conda activate stgcn

# 安装依赖
pip install -r requirements.txt
```

### 2. 准备数据

按照以下结构准备数据集：

```
dataset/
├── landslide_displacement.csv    # [时间步数, 监测点数]
└── adjacency_matrix.csv          # [监测点数, 监测点数]
```

**数据格式要求：**

- **位移数据**：无表头、无索引。形状 [时间步数 × 监测点数]
- **邻接矩阵**：对称矩阵、无表头。取值范围0-1（归一化权重）

### 3. 更新配置

编辑 `main.py` 参数：

```python
parser.add_argument('--n_route', type=int, default=5241)      # 你的节点数
parser.add_argument('--graph', type=str, default='adjacency_matrix.csv')
parser.add_argument('--n_his', type=int, default=10)          # 历史时间步
parser.add_argument('--n_pred', type=int, default=9)          # 预测时间步
parser.add_argument('--batch_size', type=int, default=8)
parser.add_argument('--epoch', type=int, default=100)
parser.add_argument('--lr', type=float, default=1e-3)
```

### 4. 训练模型

```bash
python main.py --n_route 228 --graph adjacency_matrix.csv --epoch 50
```

模型将每10个epoch保存到 `output/models/` 目录。

### 5. 测试/推理

```bash
python main.py --n_route 228 --graph adjacency_matrix.csv
```

结果将被打印输出，并可保存到 `output/` 目录。

### 监控训练过程

查看TensorBoard日志：

```bash
tensorboard --logdir=output/tensorboard
```

---

## Advanced Configuration / 高级配置

### Custom Graph Kernel

Modify `main.py` to use custom kernel approximation:

```python
# Chebyshev polynomial approximation (default)
Lk = cheb_poly_approx(L, Ks, n)

# First-order approximation
Lk = first_approx(W, n)
```

### Model Architecture

Edit block configurations in `main.py`:

```python
blocks = [[1, 32, 64], [64, 32, 128]]  # [input_channels, internal, output]
```

### Training Hyperparameters

```python
--opt RMSProp              # Optimizer: RMSProp, Adam, etc.
--inf_mode merge           # Inference mode: merge or step
--ks 3                     # Spatial kernel size
--kt 3                     # Temporal kernel size
```

---

## Troubleshooting / 故障排除

### GPU Memory Error

Reduce batch size:
```bash
--batch_size 4
```

### CUDA Version Mismatch

Check CUDA version:
```bash
nvidia-smi
```

Create environment-specific conda installation:
```bash
conda create -n stgcn-cpu python=3.7
pip install tensorflow==1.14.0
```

### Data Loading Issues

Verify data format:
- No commas, headers, or indices
- Square adjacency matrix
- Correct file paths in `main.py`
