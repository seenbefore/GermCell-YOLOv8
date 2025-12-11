from ultralytics import YOLO
import os
import sys
import argparse

def main():
    # 获取项目根目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    # 解析命令行参数
    parser = argparse.ArgumentParser(description="导出YOLOv8模型")
    parser.add_argument("--model", type=str, default=None, help="模型路径（可选）")
    parser.add_argument("--format", type=str, default="onnx", choices=["onnx", "pt", "openvino", "engine", "torchscript"],
                        help="导出格式（默认: onnx）")
    args = parser.parse_args()
    
    # 确定模型路径
    if args.model:
        model_path = args.model
        if not os.path.isabs(model_path):
            model_path = os.path.join(project_root, model_path)
    else:
        # 默认使用最新的训练结果
        model_path = os.path.join(project_root, "runs", "detect", "train", "weights", "best.pt")
        if not os.path.exists(model_path):
            model_path = os.path.join(project_root, "runs", "detect", "exp", "weights", "best.pt")
    
    if not os.path.exists(model_path):
        print(f"错误：找不到模型文件: {model_path}")
        print("请先训练模型，或使用 --model 参数指定模型路径")
        sys.exit(1)
    
    print(f"导出模型: {model_path}")
    print(f"导出格式: {args.format}")
    
    model = YOLO(model_path)
    model.export(format=args.format)

if __name__ == "__main__":
    main()
