#yolo算法检测示例代码

#1.导包
from ultralytics import YOLO

#2.初始化模型
model=YOLO('yolo11n.pt')

#3.将待检测图像作为参数,给模型进行检测,并且保存检测结果
result=model(source='ultralytics/assets', save=True)
#model(source='', save=True)
#model(source=0, show=True,save=True)