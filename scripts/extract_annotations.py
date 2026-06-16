# 使用Python处理标注的示例代码
import os
import numpy as np


def extract_annotations(label_dir, img_size=640):
    wh = []
    for label_file in os.listdir(label_dir):
        with open(os.path.join(label_dir, label_file)) as f:
            for line in f.readlines():
                _, _, _, w, h = map(float, line.strip().split())
                wh.append([w * img_size, h * img_size])
    return np.array(wh)


# 假设标注文件存放在./labels目录
target_sizes = extract_annotations('G:/bs/a4907-main/dataset/HRSC2016_YOLO/labels/train')
print(f"共提取到{len(target_sizes)}个有效目标框")