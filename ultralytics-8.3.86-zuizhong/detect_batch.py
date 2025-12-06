import cv2
import time
import os
from ultralytics import YOLO

def detect_video(video_path, save_path, model):
    """单个视频检测并保存"""
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"❌ 无法打开视频: {video_path}")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(save_path, fourcc, fps, (w, h))

    prev_time = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # YOLO 推理
        results = model(frame)
        annotated_frame = results[0].plot()

        # FPS 计算
        curr_time = time.time()
        fps_text = 1 / (curr_time - prev_time) if prev_time > 0 else 0
        prev_time = curr_time
        cv2.putText(annotated_frame, f"FPS: {fps_text:.2f}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        out.write(annotated_frame)

    cap.release()
    out.release()
    print(f"✅ {os.path.basename(video_path)} 检测完成，保存到 {save_path}")


def batch_detect(video_dir="datasets",
                 output_dir="outputs",
                 model_path="runs/detect/train/weights/best.pt"):
    """批量检测 datasets 下的视频"""
    os.makedirs(output_dir, exist_ok=True)

    # 加载 YOLO 模型
    model = YOLO(model_path)

    # 遍历 datasets 下的视频
    for file in os.listdir(video_dir):
        if file.lower().endswith((".mp4", ".avi", ".mov", ".mkv")):
            video_path = os.path.join(video_dir, file)
            save_path = os.path.join(output_dir, f"det_{file}")
            detect_video(video_path, save_path, model)


if __name__ == "__main__":
    batch_detect(video_dir="datasets",
                 output_dir="outputs",
                 model_path="runs/detect/train/weights/best.pt")
