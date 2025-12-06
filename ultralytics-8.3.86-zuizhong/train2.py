import os
import argparse
from ultralytics import YOLO

def parse_args():
    parser = argparse.ArgumentParser(description="YOLO 训练脚本")
    parser.add_argument("--data", type=str, default="myvideo.yaml", help="数据集配置文件路径")
    parser.add_argument("--epochs", type=int, default=50, help="训练轮数")
    parser.add_argument("--workers", type=int, default=-1,
                        help="数据加载线程数，-1 表示自动分配，0 表示单线程")
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()

    # 自动分配 workers
    if args.workers == -1:
        cpu_count = os.cpu_count() or 1
        workers = max(0, min(cpu_count // 2, 8))  # 一般取核心数一半，最多 8
        print(f"检测到 CPU 核心数: {cpu_count}，自动设置 workers={workers}")
    else:
        workers = args.workers
        print(f"手动指定 workers={workers}")

    # 初始化模型
    model = YOLO("yolo11n.pt")

    # 开始训练
    model.train(
        data=args.data,
        workers=workers,
        epochs=args.epochs
    )
    