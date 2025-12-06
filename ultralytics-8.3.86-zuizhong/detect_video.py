import cv2
import time
from ultralytics import YOLO

def run_detection(source="datasets/BVN.mp4",
                  save_path="output.mp4",
                  model_path="runs/detect/train/weights/best.pt",
                  use_camera=False):
    """
    实时检测视频/摄像头，并保存带标注的视频
    :param source: 输入视频路径，如果 use_camera=True 则忽略
    :param save_path: 输出视频保存路径
    :param model_path: 训练好的 YOLO 模型路径
    :param use_camera: 是否使用摄像头（True=摄像头，False=本地视频）
    """

    # 1. 加载模型
    model = YOLO(model_path)

    # 2. 打开视频源
    if use_camera:
        cap = cv2.VideoCapture(0)  # 摄像头
    else:
        cap = cv2.VideoCapture(source)  # 本地视频

    if not cap.isOpened():
        print("❌ 无法打开视频源！")
        return

    # 3. 获取视频参数
    fps = cap.get(cv2.CAP_PROP_FPS) if not use_camera else 30
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # 4. 设置保存输出视频
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(save_path, fourcc, fps, (w, h))

    # 5. 开始循环
    prev_time = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # 6. 模型推理
        results = model(frame)

        # 7. 绘制检测结果
        annotated_frame = results[0].plot()

        # 8. 计算 FPS
        curr_time = time.time()
        fps_text = 1 / (curr_time - prev_time) if prev_time > 0 else 0
        prev_time = curr_time

        # 显示 FPS
        cv2.putText(annotated_frame, f"FPS: {fps_text:.2f}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # 9. 显示窗口
        cv2.imshow("YOLO Detection", annotated_frame)

        # 10. 保存到视频
        out.write(annotated_frame)

        # 按 q 退出
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # 11. 释放资源
    cap.release()
    out.release()
    cv2.destroyAllWindows()
    print(f"✅ 检测结束，结果已保存到: {save_path}")


if __name__ == "__main__":
    # 检测 datasets 下的 BVN.mp4
    run_detection(source="datasets/BVN.mp4",
                  save_path="output.mp4",
                  model_path="runs/detect/train/weights/best.pt",
                  use_camera=False)

    # 如果要检测摄像头，把上面注释掉，改成这一行：
    # run_detection(save_path="camera_output.mp4",
    #               model_path="runs/detect/train/weights/best.pt",
    #               use_camera=True)
