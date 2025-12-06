from ultralytics import YOLO

model = YOLO('yolo11n.pt')

# data指定模型训练yaml文件的路径
# worker指定数据加载的工作线程 设置为0
# epochs指定训练轮数

model.train(data='myvideo.yaml',workers=6,epochs=50)