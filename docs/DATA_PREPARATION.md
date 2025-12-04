# Data Preparation Guide / 数据准备指南

## English

### Overview

This guide explains how to prepare your InSAR landslide displacement data for use with STGCN.

### Data Requirements

#### 1. Displacement Data CSV

**File**: `landslide_displacement.csv` (or any name)

**Format**:
- Shape: [time_steps × num_monitoring_points]
- No header row
- No index column
- Values: Float numbers (displacement measurements)
- Delimiter: Comma

**Example**:
```
10.2,10.5,10.3,10.6,...
10.3,10.6,10.2,10.7,...
10.4,10.5,10.1,10.8,...
...
```

**Data Preprocessing**:
- Remove NaN values (fill with interpolation or mean)
- Ensure consistent time intervals
- Normalize using Z-score: `(x - mean) / std`

#### 2. Adjacency Matrix CSV

**File**: `adjacency_matrix.csv`

**Format**:
- Shape: [num_monitoring_points × num_monitoring_points]
- Symmetric matrix
- Values: 0 to 1 (weighted edges)
- No header row
- No index column
- Sparse matrix (many zeros) is OK

**Construction Methods**:

**Method 1: Distance-based (Gaussian kernel)**
```python
import numpy as np

# Assuming you have coordinates (lat, lon) for each point
coordinates = np.array([[x1, y1], [x2, y2], ...])

# Calculate distances
def gaussian_kernel(distances, sigma=1.0, threshold=0.1):
    W = np.exp(-distances**2 / (sigma**2))
    W[W < threshold] = 0  # Sparse matrix
    np.fill_diagonal(W, 0)
    return W

# Compute pairwise distances
from scipy.spatial.distance import pdist, squareform
distances = squareform(pdist(coordinates, metric='euclidean'))

W = gaussian_kernel(distances)
```

**Method 2: From InSAR coherence**
```python
# If you have coherence data between point pairs
coherence_matrix = np.loadtxt('coherence.csv', delimiter=',')
W = coherence_matrix  # Already 0-1 range
```

**Method 3: Manual specification**
```python
# Define connections based on domain knowledge
W = np.zeros((num_points, num_points))
# Set W[i, j] = weight for connected points
# Leave W[i, j] = 0 for unconnected points
```

**Example**:
```
0,0.8,0.2,0.0,...
0.8,0,0.7,0.1,...
0.2,0.7,0,0.9,...
...
```

### Data Splitting

STGCN requires splitting data into train/val/test sets.

**Default split** (in `data_utils.py`):
```python
n_train, n_val, n_test = 207, 19, 21  # Total: 247 days
```

**Customize split**:
Edit in `data_loader/data_utils.py`:
```python
def data_gen(file_path, train_val_test, num_nodes, window_size):
    # train_val_test = (n_train, n_val, n_test)
    ...
```

### Example Data Preparation Script

```python
import pandas as pd
import numpy as np
from scipy.spatial.distance import pdist, squareform

# 1. Load raw displacement data
raw_data = pd.read_csv('raw_insar_data.csv')  # with headers
displacement = raw_data.iloc[:, 1:].values  # Remove date column

# 2. Data cleaning
# Remove outliers using IQR method
Q1 = np.percentile(displacement, 25)
Q3 = np.percentile(displacement, 75)
IQR = Q3 - Q1
mask = (displacement >= Q1 - 1.5*IQR) & (displacement <= Q3 + 1.5*IQR)
displacement[~mask] = np.nan

# 3. Fill missing values
from sklearn.impute import SimpleImputer
imputer = SimpleImputer(strategy='linear')
displacement = imputer.fit_transform(displacement)

# 4. Normalize (Z-score)
mean = displacement.mean(axis=0)
std = displacement.std(axis=0)
displacement = (displacement - mean) / std

# 5. Save displacement data
np.savetxt('dataset/landslide_displacement.csv',
           displacement, delimiter=',', fmt='%.6f')

# 6. Create adjacency matrix
coordinates = pd.read_csv('monitoring_points.csv')  # [lon, lat]
coords = coordinates[['longitude', 'latitude']].values

distances = squareform(pdist(coords, metric='euclidean'))
sigma = np.percentile(distances[distances > 0], 75)  # Use 75th percentile
W = np.exp(-distances**2 / (2 * sigma**2))
W[W < 0.1] = 0
np.fill_diagonal(W, 0)

# 7. Save adjacency matrix
np.savetxt('dataset/adjacency_matrix.csv',
           W, delimiter=',', fmt='%.6f')

print(f"Data prepared:")
print(f"  Displacement: {displacement.shape}")
print(f"  Adjacency Matrix: {W.shape}")
```

---

## 中文

### 概述

本指南解释如何准备InSAR滑坡位移数据用于STGCN模型。

### 数据要求

#### 1. 位移数据CSV文件

**文件名**: `landslide_displacement.csv` (或任意名称)

**格式**:
- 形状: [时间步数 × 监测点数]
- 无表头行
- 无索引列
- 数值: 浮点数（位移测量值）
- 分隔符: 逗号

**示例**:
```
10.2,10.5,10.3,10.6,...
10.3,10.6,10.2,10.7,...
10.4,10.5,10.1,10.8,...
...
```

**数据预处理**:
- 移除NaN值（使用插值或均值填充）
- 确保时间间隔一致
- 使用Z-score标准化：`(x - 均值) / 标准差`

#### 2. 邻接矩阵CSV文件

**文件名**: `adjacency_matrix.csv`

**格式**:
- 形状: [监测点数 × 监测点数]
- 对称矩阵
- 数值: 0到1（加权边）
- 无表头行
- 无索引列
- 稀疏矩阵（许多零）也可以

**构造方法**:

**方法1: 基于距离（高斯核）**
```python
import numpy as np

# 假设有每个点的坐标 (纬度, 经度)
coordinates = np.array([[x1, y1], [x2, y2], ...])

# 计算距离
def gaussian_kernel(distances, sigma=1.0, threshold=0.1):
    W = np.exp(-distances**2 / (sigma**2))
    W[W < threshold] = 0  # 稀疏矩阵
    np.fill_diagonal(W, 0)
    return W

# 计算点对距离
from scipy.spatial.distance import pdist, squareform
distances = squareform(pdist(coordinates, metric='euclidean'))

W = gaussian_kernel(distances)
```

**方法2: 从InSAR相干性**
```python
# 如果有点对间的相干性数据
coherence_matrix = np.loadtxt('coherence.csv', delimiter=',')
W = coherence_matrix  # 已在0-1范围内
```

**方法3: 手动指定**
```python
# 基于领域知识定义连接
W = np.zeros((num_points, num_points))
# 为连接的点设置 W[i, j] = 权重
# 为未连接的点保留 W[i, j] = 0
```

**示例**:
```
0,0.8,0.2,0.0,...
0.8,0,0.7,0.1,...
0.2,0.7,0,0.9,...
...
```

### 数据分割

STGCN需要将数据分为训练/验证/测试集。

**默认分割** (在 `data_utils.py`):
```python
n_train, n_val, n_test = 207, 19, 21  # 总计: 247天
```

**自定义分割**:
编辑 `data_loader/data_utils.py`:
```python
def data_gen(file_path, train_val_test, num_nodes, window_size):
    # train_val_test = (n_train, n_val, n_test)
    ...
```

### 数据准备脚本示例

```python
import pandas as pd
import numpy as np
from scipy.spatial.distance import pdist, squareform

# 1. 加载原始位移数据
raw_data = pd.read_csv('raw_insar_data.csv')  # 有表头
displacement = raw_data.iloc[:, 1:].values  # 移除日期列

# 2. 数据清洁
# 使用IQR方法移除异常值
Q1 = np.percentile(displacement, 25)
Q3 = np.percentile(displacement, 75)
IQR = Q3 - Q1
mask = (displacement >= Q1 - 1.5*IQR) & (displacement <= Q3 + 1.5*IQR)
displacement[~mask] = np.nan

# 3. 填充缺失值
from sklearn.impute import SimpleImputer
imputer = SimpleImputer(strategy='linear')
displacement = imputer.fit_transform(displacement)

# 4. 标准化 (Z-score)
mean = displacement.mean(axis=0)
std = displacement.std(axis=0)
displacement = (displacement - mean) / std

# 5. 保存位移数据
np.savetxt('dataset/landslide_displacement.csv',
           displacement, delimiter=',', fmt='%.6f')

# 6. 创建邻接矩阵
coordinates = pd.read_csv('monitoring_points.csv')  # [经度, 纬度]
coords = coordinates[['longitude', 'latitude']].values

distances = squareform(pdist(coords, metric='euclidean'))
sigma = np.percentile(distances[distances > 0], 75)  # 使用75分位数
W = np.exp(-distances**2 / (2 * sigma**2))
W[W < 0.1] = 0
np.fill_diagonal(W, 0)

# 7. 保存邻接矩阵
np.savetxt('dataset/adjacency_matrix.csv',
           W, delimiter=',', fmt='%.6f')

print(f"数据已准备:")
print(f"  位移数据: {displacement.shape}")
print(f"  邻接矩阵: {W.shape}")
```

---

## Common Issues / 常见问题

### Issue: "Shape mismatch" error

**Solution**: Ensure all files have consistent dimensions:
- displacement.csv: [time_steps × num_nodes]
- adjacency_matrix.csv: [num_nodes × num_nodes]

### Issue: "File not found"

**Solution**:
1. Check file paths in `main.py`
2. Ensure files are in `dataset/` directory
3. Use absolute paths if relative paths don't work

### Issue: "NaN or Inf values"

**Solution**:
1. Check data normalization
2. Verify no division by zero in adjacency matrix
3. Fill missing values before saving

### Issue: "GPU out of memory"

**Solution**:
1. Reduce `batch_size` in `main.py`
2. Reduce `n_route` (use subset of nodes)
3. Use CPU: `os.environ["CUDA_VISIBLE_DEVICES"] = "-1"`
