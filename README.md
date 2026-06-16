# YOLOv5 舰船目标检测

基于 [YOLOv5](https://github.com/ultralytics/yolov5) 的舰船检测项目，支持检测帆船、军舰、货船、游轮等 10 类目标。

## 环境配置

```bash
# 创建环境
conda create -n yolov5 python=3.11 -y
conda activate yolov5

# 安装依赖
cd D:\舰船识别\yolov5\yolov5
pip install -r requirements.txt
```

## 项目结构

```
.
├── detect.py                     # 目标检测推理（核心入口）
├── train.py                      # 模型训练
├── val.py                        # 模型验证
├── hubconf.py                    # PyTorch Hub 接口
│
├── models/                       # 模型定义
│   ├── common.py                 # 网络模块
│   ├── yolo.py                   # YOLOv5 架构
│   ├── hub/                      # 预定义模型配置
│   └── segment/                  # 分割模型配置
│
├── utils/                        # 工具函数
│   ├── dataloaders.py            # 数据加载
│   ├── augmentations.py          # 数据增强
│   ├── general.py                # 通用工具
│   ├── plots.py                  # 可视化
│   └── loss.py                   # 损失函数
│
├── data/                         # 数据配置
│   ├── hrsc_yolo.yaml            # 本项目数据集配置
│   └── hyps/                     # 超参数配置
│
├── classify/                     # 分类任务
├── segment/                      # 分割任务
│
├── scripts/                      # 辅助脚本
│   ├── export.py                 # 模型导出（ONNX / TensorRT）
│   ├── benchmarks.py             # 性能测试
│   ├── calc_anchors.py           # 锚框计算
│   └── extract_annotations.py    # 标注提取
│
└── requirements.txt              # 依赖列表
```

## 检测类别（10 类）

| ID | 类别 | 英文 |
|----|------|------|
| 0 | 帆船 | fanchuan |
| 1 | 人 | person |
| 2 | 其他船 | otherboat |
| 3 | 游轮 | youlun |
| 4 | 飞机 | airplane |
| 5 | **军舰** | warship |
| 6 | 游艇 | yacht |
| 7 | 货船 | Cargoship |
| 8 | 鸟 | bird |
| 9 | 鱼 | fish |

## 推理

```bash
# 对图片推理
python detect.py --weights best.pt --source test.jpg

# 对视频推理
python detect.py --weights best.pt --source video.mp4

# 对文件夹批量推理
python detect.py --weights best.pt --source path/to/images/

# 只检测指定类别（如军舰 + 货船）
python detect.py --weights best.pt --source test.jpg --classes 5 7

# 实时摄像头
python detect.py --weights best.pt --source 0
```

### 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--weights` | 模型权重路径 | `best.pt` |
| `--source` | 输入（图片/视频/目录/摄像头） | `data/images` |
| `--conf-thres` | 置信度阈值 | `0.25` |
| `--iou-thres` | NMS IoU 阈值 | `0.45` |
| `--device` | GPU 设备号或 `cpu` | 自动 |
| `--save-txt` | 保存 txt 标注 | 否 |
| `--save-crop` | 保存裁剪目标 | 否 |
| `--view-img` | 实时显示结果 | 否 |
| `--augment` | 测试增强（更准但慢） | 否 |

结果保存在 `runs/detect/exp/` 目录下。

## 训练

```bash
# 从头训练
python train.py --data data/hrsc_yolo.yaml --cfg models/yolov5s.yaml --weights '' --batch 16

# 微调预训练模型
python train.py --data data/hrsc_yolo.yaml --weights yolov5s.pt --batch 16 --epochs 100
```

## 导出

```bash
# 导出 ONNX
python scripts/export.py --weights best.pt --include onnx --img 640

# 导出 TensorRT（GPU 加速）
python scripts/export.py --weights best.pt --include engine --device 0
```
