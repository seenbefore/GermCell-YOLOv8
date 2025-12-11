from ultralytics import YOLO
import os
import sys

def main():
    # 获取项目根目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    # 模型路径：优先使用最新的训练结果
    model_path = os.path.join(project_root, "runs", "detect", "train", "weights", "best.pt")
    if not os.path.exists(model_path):
        # 如果不存在，尝试使用 exp 目录
        model_path = os.path.join(project_root, "runs", "detect", "exp", "weights", "best.pt")
        if not os.path.exists(model_path):
            print(f"错误：找不到模型文件。请先训练模型或指定正确的模型路径。")
            print(f"尝试查找路径: {model_path}")
            sys.exit(1)
    
    # 推理源：使用验证集或测试图像
    source = os.path.join(project_root, "dataset", "images", "val")
    if not os.path.exists(source):
        source = os.path.join(project_root, "dataset", "images", "test")
        if not os.path.exists(source):
            print(f"警告：找不到推理源目录，使用默认路径: {source}")
    
    print(f"使用模型: {model_path}")
    print(f"推理源: {source}")
    
    model = YOLO(model_path)
    model.predict(
        source=source,
        save=True,
        conf=0.5
    )

if __name__ == "__main__":
    main()
