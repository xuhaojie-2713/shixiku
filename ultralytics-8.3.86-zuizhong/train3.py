import os
import argparse
from ultralytics import YOLO
import shutil

def check_dataset_structure():
    """检查数据集目录结构"""
    print("🔍 检查数据集目录结构...")
    
    # 检查必要的目录是否存在
    required_dirs = [
        'datasets/datasets-train3/train/images',
        'datasets/datasets-train3/valid/images'
    ]
    
    missing_dirs = []
    for dir_path in required_dirs:
        if not os.path.exists(dir_path):
            missing_dirs.append(dir_path)
            print(f"❌ 缺失目录: {dir_path}")
        else:
            # 检查目录中是否有图像文件
            image_files = [f for f in os.listdir(dir_path) 
                          if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
            if len(image_files) == 0:
                print(f"⚠️ {dir_path} - 未找到任何图像文件")
            else:
                print(f"✅ {dir_path} - 找到 {len(image_files)} 张图像")
    
    return len(missing_dirs) == 0

def create_missing_dirs():
    """创建缺失的目录"""
    dirs_to_create = [
        'datasets/datasets-train3/train/images',
        'datasets/datasets-train3/train/labels',
        'datasets/datasets-train3/datasets-train3/valid/images', 
        'datasets/datasets-train3/valid/labels',
        'datasets/datasets-train3/test/images',
        'datasets/datasets-train3/test/labels',
        'runs/vehicle'  # 确保训练输出目录存在
    ]
    
    for dir_path in dirs_to_create:
        os.makedirs(dir_path, exist_ok=True)
        print(f"📁 创建目录: {dir_path}")

def parse_args():
    parser = argparse.ArgumentParser(description="YOLO 车辆数据集训练脚本")
    parser.add_argument("--data", type=str, default="data.yaml", help="数据集配置文件路径")
    parser.add_argument("--epochs", type=int, default=50, help="训练轮数")
    parser.add_argument("--batch", type=int, default=16, help="batch size")
    parser.add_argument("--workers", type=int, default=-1,
                        help="数据加载线程数，-1 表示自动分配，0 表示单线程")
    parser.add_argument("--fix-dirs", action="store_true", 
                       help="自动创建缺失的目录结构")
    parser.add_argument("--model", type=str, default="yolo11n.pt", 
                       help="使用的模型权重文件，默认为yolo11n.pt")
    return parser.parse_args()

def find_latest_exp_dir(base_dir):
    """查找最新的实验目录（exp, exp2, exp3...）"""
    if not os.path.exists(base_dir):
        return None
    
    exp_dirs = []
    for dir_name in os.listdir(base_dir):
        if dir_name.startswith("exp"):
            dir_path = os.path.join(base_dir, dir_name)
            if os.path.isdir(dir_path):
                # 提取数字部分
                if dir_name == "exp":
                    exp_num = 1
                else:
                    try:
                        exp_num = int(dir_name[3:])
                    except ValueError:
                        continue
                exp_dirs.append((exp_num, dir_path))
    
    if not exp_dirs:
        return None
    
    # 返回最新的（数字最大的）实验目录
    exp_dirs.sort(reverse=True, key=lambda x: x[0])
    return exp_dirs[0][1]

if __name__ == "__main__":
    args = parse_args()

    # 检查数据集结构
    if not check_dataset_structure():
        print("\n⚠️ 数据集目录结构不完整！")
        
        if args.fix_dirs:
            print("自动创建缺失目录...")
            create_missing_dirs()
            print("✅ 目录结构已创建完成")
            print("请将图像文件放入对应的目录中，然后重新运行训练脚本。")
            exit(0)
        else:
            print("\n💡 解决方案：")
            print("1. 使用 --fix-dirs 参数自动创建目录结构")
            print("2. 手动创建缺失的目录")
            print("3. 检查 data.yaml 文件中的路径配置")
            print("\n执行命令: python train2.py --fix-dirs")
            exit(1)

    # 自动分配 workers
    if args.workers == -1:
        cpu_count = os.cpu_count() or 1
        workers = max(0, min(cpu_count // 2, 8))
        print(f"🖥️  检测到 CPU 核心数: {cpu_count}，自动设置 workers={workers}")
    else:
        workers = args.workers
        print(f"🔧 手动指定 workers={workers}")

    # 检查data.yaml文件是否存在
    if not os.path.exists(args.data):
        print(f"❌ 配置文件 {args.data} 不存在！")
        # 创建正确的data.yaml文件
        correct_yaml = """train: datasets/train/images
val: datasets/valid/images
test: datasets/test/images

nc: 12
names: [
    '大型巴士',
    '大型卡车', 
    '巴士-L',
    '巴士-S',
    '轿车',
    '中型卡车',
    '小型巴士',
    '小型卡车',
    '卡车-L',
    '卡车-M',
    '卡车-S',
    '卡车-XL'
]"""
        with open('data.yaml', 'w', encoding='utf-8') as f:
            f.write(correct_yaml)
        print("✅ 已创建正确的 data.yaml 配置文件")

    # 加载预训练权重
    print(f"🚀 加载 {args.model} 预训练模型...")
    try:
        model = YOLO(args.model)
    except Exception as e:
        print(f"❌ 加载模型失败: {e}")
        exit(1)

    # 开始训练
    try:
        print("🎯 开始训练...")
        # 保存训练结果，用于获取实际保存路径
        results = model.train(
            data=args.data,
            epochs=args.epochs,
            batch=args.batch,
            workers=workers,
            project="runs/vehicle",
            name="exp",
            patience=20,  # 早停耐心值
            save=True,
            val=True  # 确保验证开启
        )
        
        # 获取实际的训练目录
        train_dir = results.save_dir
        print(f"📂 训练结果保存目录: {train_dir}")
        
    except Exception as e:
        print(f"❌ 训练失败: {e}")
        print("\n🔧 故障排除建议:")
        print("1. 检查 datasets/ 目录下是否有图像文件")
        print("2. 确认 data.yaml 中的路径正确")
        print("3. 检查图像文件格式是否支持")
        print("4. 尝试减小batch size（内存不足时）")
        exit(1)

    # 复制最佳权重 - 使用更可靠的方法
    try:
        # 尝试从训练结果中获取最佳权重路径
        weights_dir = os.path.join(train_dir, "weights")
        
        # 检查可能的权重文件
        possible_weights = [
            os.path.join(weights_dir, "best.pt"),
            os.path.join(weights_dir, "last.pt")  # 备选方案
        ]
        
        found_weight = None
        for weight_path in possible_weights:
            if os.path.exists(weight_path):
                found_weight = weight_path
                break
        
        if found_weight:
            # 复制权重文件
            dest_path = "vehicle_best.pt"
            shutil.copy(found_weight, dest_path)
            print(f"✅ 权重文件已复制: {found_weight} -> {dest_path}")
        else:
            # 如果找不到，尝试查找最新的exp目录
            print(f"⚠️ 在 {weights_dir} 中未找到权重文件")
            latest_exp = find_latest_exp_dir("runs/vehicle")
            if latest_exp:
                print(f"🔍 尝试查找最新实验目录: {latest_exp}")
                weights_dir = os.path.join(latest_exp, "weights")
                for weight_path in possible_weights:
                    if os.path.exists(weight_path):
                        found_weight = weight_path
                        break
            
            if found_weight:
                shutil.copy(found_weight, "vehicle_best.pt")
                print(f"✅ 从最新实验找到权重文件并复制: {found_weight}")
            else:
                print("❌ 未找到任何权重文件")
                print("💡 可能的原因:")
                print("1. 训练未完成或提前终止")
                print("2. 验证集为空导致无法计算mAP指标")
                print("3. 权限问题导致无法保存文件")
                
    except Exception as e:
        print(f"❌ 复制权重文件时出错: {e}")

    print("🎉 训练流程完成！")
