# calculate_anchors.py
import utils.autoanchor as autoAC

# 参数详解：
# path: 你的数据集配置文件（例如 data/my_dataset.yaml）[reference:1]
# n: 锚框的数量，通常设为9，对应3个检测层 x 3个不同尺寸 [reference:2]
# img_size: 训练时使用的图像尺寸，默认是640 [reference:3]
# thr: 锚框宽高比阈值，来自hyp文件中的anchor_t参数，通常是4.0 [reference:4]
# gen: K-means聚类算法的迭代次数，默认1000次 [reference:5]
# verbose: 是否打印详细计算过程，设为True即可 [reference:6]
new_anchors = autoAC.kmean_anchors('./data/your_dataset.yaml', 9, 640, 4.0, 1000, True)
print("\n计算好的推荐锚框是:\n", new_anchors)