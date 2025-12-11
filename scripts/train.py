from ultralytics import YOLO

def main():
    model = YOLO("yolov8n.pt")   # 用 yolov8n 测试
    model.train(
        data="configs/data.yaml",
        imgsz=640,
        epochs=50,
        batch=16,
        workers=4,
        device="cuda"
    )

if __name__ == "__main__":
    main()
