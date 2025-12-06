{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "a4f2e829",
   "metadata": {},
   "outputs": [],
   "source": [
    "a=10"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "6a70547b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "20\n"
     ]
    }
   ],
   "source": [
    "print(a)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "a6eded49",
   "metadata": {},
   "outputs": [],
   "source": [
    "a=20"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "dd7414c0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "image 1/2 c:\\Users\\27659\\Desktop\\\\\\\\ultralytics-8.3.86\\ultralytics\\assets\\bus.jpg: 640x480 4 persons, 1 bus, 44.4ms\n",
      "image 2/2 c:\\Users\\27659\\Desktop\\\\\\\\ultralytics-8.3.86\\ultralytics\\assets\\zidane.jpg: 384x640 2 persons, 1 tie, 34.3ms\n",
      "Speed: 3.4ms preprocess, 39.3ms inference, 1.6ms postprocess per image at shape (1, 3, 384, 640)\n",
      "Results saved to \u001b[1mruns\\detect\\predict6\u001b[0m\n"
     ]
    }
   ],
   "source": [
    "#yolo算法检测示例代码\n",
    "\n",
    "#1.导包\n",
    "from ultralytics import YOLO\n",
    "\n",
    "#2.初始化模型\n",
    "model=YOLO('yolo11n.pt')\n",
    "\n",
    "#3.将待检测图像作为参数,给模型进行检测,并且保存检测结果\n",
    "result=model(source='ultralytics/assets', save=True)\n",
    "#model(source='', save=True)\n",
    "#model(source=0, show=True,save=True)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "34d64310",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "2"
      ]
     },
     "execution_count": 8,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "len(result)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "8de52902",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "image 1/1 c:\\Users\\27659\\Desktop\\\\\\\\ultralytics-8.3.86\\ultralytics\\assets\\bus.jpg: 640x480 4 persons, 1 bus, 43.0ms\n",
      "Speed: 4.0ms preprocess, 43.0ms inference, 1.7ms postprocess per image at shape (1, 3, 640, 480)\n",
      "Results saved to \u001b[1mruns\\detect\\predict7\u001b[0m\n"
     ]
    }
   ],
   "source": [
    "#yolo算法检测示例代码\n",
    "\n",
    "#1.导包\n",
    "from ultralytics import YOLO\n",
    "\n",
    "#2.初始化模型\n",
    "model=YOLO('yolo11n.pt')\n",
    "\n",
    "#3.将待检测图像作为参数,给模型进行检测,并且保存检测结果\n",
    "result=model(source='ultralytics/assets/bus.jpg', save=True)\n",
    "#model(source='', save=True)\n",
    "#model(source=0, show=True,save=True)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 11,
   "id": "94158b84",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "1"
      ]
     },
     "execution_count": 11,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "len(result)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 10,
   "id": "1d63cb10",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "ultralytics.engine.results.Results object with attributes:\n",
       "\n",
       "boxes: ultralytics.engine.results.Boxes object\n",
       "keypoints: None\n",
       "masks: None\n",
       "names: {0: 'person', 1: 'bicycle', 2: 'car', 3: 'motorcycle', 4: 'airplane', 5: 'bus', 6: 'train', 7: 'truck', 8: 'boat', 9: 'traffic light', 10: 'fire hydrant', 11: 'stop sign', 12: 'parking meter', 13: 'bench', 14: 'bird', 15: 'cat', 16: 'dog', 17: 'horse', 18: 'sheep', 19: 'cow', 20: 'elephant', 21: 'bear', 22: 'zebra', 23: 'giraffe', 24: 'backpack', 25: 'umbrella', 26: 'handbag', 27: 'tie', 28: 'suitcase', 29: 'frisbee', 30: 'skis', 31: 'snowboard', 32: 'sports ball', 33: 'kite', 34: 'baseball bat', 35: 'baseball glove', 36: 'skateboard', 37: 'surfboard', 38: 'tennis racket', 39: 'bottle', 40: 'wine glass', 41: 'cup', 42: 'fork', 43: 'knife', 44: 'spoon', 45: 'bowl', 46: 'banana', 47: 'apple', 48: 'sandwich', 49: 'orange', 50: 'broccoli', 51: 'carrot', 52: 'hot dog', 53: 'pizza', 54: 'donut', 55: 'cake', 56: 'chair', 57: 'couch', 58: 'potted plant', 59: 'bed', 60: 'dining table', 61: 'toilet', 62: 'tv', 63: 'laptop', 64: 'mouse', 65: 'remote', 66: 'keyboard', 67: 'cell phone', 68: 'microwave', 69: 'oven', 70: 'toaster', 71: 'sink', 72: 'refrigerator', 73: 'book', 74: 'clock', 75: 'vase', 76: 'scissors', 77: 'teddy bear', 78: 'hair drier', 79: 'toothbrush'}\n",
       "obb: None\n",
       "orig_img: array([[[119, 146, 172],\n",
       "        [121, 148, 174],\n",
       "        [122, 152, 177],\n",
       "        ...,\n",
       "        [161, 171, 188],\n",
       "        [160, 170, 187],\n",
       "        [160, 170, 187]],\n",
       "\n",
       "       [[120, 147, 173],\n",
       "        [122, 149, 175],\n",
       "        [123, 153, 178],\n",
       "        ...,\n",
       "        [161, 171, 188],\n",
       "        [160, 170, 187],\n",
       "        [160, 170, 187]],\n",
       "\n",
       "       [[123, 150, 176],\n",
       "        [124, 151, 177],\n",
       "        [125, 155, 180],\n",
       "        ...,\n",
       "        [161, 171, 188],\n",
       "        [160, 170, 187],\n",
       "        [160, 170, 187]],\n",
       "\n",
       "       ...,\n",
       "\n",
       "       [[183, 182, 186],\n",
       "        [179, 178, 182],\n",
       "        [180, 179, 183],\n",
       "        ...,\n",
       "        [121, 111, 117],\n",
       "        [113, 103, 109],\n",
       "        [115, 105, 111]],\n",
       "\n",
       "       [[165, 164, 168],\n",
       "        [173, 172, 176],\n",
       "        [187, 186, 190],\n",
       "        ...,\n",
       "        [102,  92,  98],\n",
       "        [101,  91,  97],\n",
       "        [103,  93,  99]],\n",
       "\n",
       "       [[123, 122, 126],\n",
       "        [145, 144, 148],\n",
       "        [176, 175, 179],\n",
       "        ...,\n",
       "        [ 95,  85,  91],\n",
       "        [ 96,  86,  92],\n",
       "        [ 98,  88,  94]]], dtype=uint8)\n",
       "orig_shape: (1080, 810)\n",
       "path: 'c:\\\\Users\\\\27659\\\\Desktop\\\\大四实训\\\\环境搭建\\\\环境搭建\\\\ultralytics-8.3.86\\\\ultralytics\\\\assets\\\\bus.jpg'\n",
       "probs: None\n",
       "save_dir: 'runs\\\\detect\\\\predict7'\n",
       "speed: {'preprocess': 4.045300011057407, 'inference': 42.95570000249427, 'postprocess': 1.7170000064652413}"
      ]
     },
     "execution_count": 10,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "result[0]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "ecbbb847",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\u001b[1;31mType:\u001b[0m           Results\n",
      "\u001b[1;31mString form:\u001b[0m   \n",
      "ultralytics.engine.results.Results object with attributes:\n",
      "           \n",
      "           boxes: ultralytics.engine.results.Box <...> reprocess': 4.045300011057407, 'inference': 42.95570000249427, 'postprocess': 1.7170000064652413}\n",
      "\u001b[1;31mLength:\u001b[0m         5\n",
      "\u001b[1;31mFile:\u001b[0m           c:\\users\\27659\\desktop\\大四实训\\环境搭建\\环境搭建\\ultralytics-8.3.86\\ultralytics\\engine\\results.py\n",
      "\u001b[1;31mDocstring:\u001b[0m     \n",
      "A class for storing and manipulating inference results.\n",
      "\n",
      "This class encapsulates the functionality for handling detection, segmentation, pose estimation,\n",
      "and classification results from YOLO models.\n",
      "\n",
      "Attributes:\n",
      "    orig_img (numpy.ndarray): Original image as a numpy array.\n",
      "    orig_shape (Tuple[int, int]): Original image shape in (height, width) format.\n",
      "    boxes (Boxes | None): Object containing detection bounding boxes.\n",
      "    masks (Masks | None): Object containing detection masks.\n",
      "    probs (Probs | None): Object containing class probabilities for classification tasks.\n",
      "    keypoints (Keypoints | None): Object containing detected keypoints for each object.\n",
      "    obb (OBB | None): Object containing oriented bounding boxes.\n",
      "    speed (Dict[str, float | None]): Dictionary of preprocess, inference, and postprocess speeds.\n",
      "    names (Dict[int, str]): Dictionary mapping class IDs to class names.\n",
      "    path (str): Path to the image file.\n",
      "    _keys (Tuple[str, ...]): Tuple of attribute names for internal use.\n",
      "\n",
      "Methods:\n",
      "    update: Updates object attributes with new detection results.\n",
      "    cpu: Returns a copy of the Results object with all tensors on CPU memory.\n",
      "    numpy: Returns a copy of the Results object with all tensors as numpy arrays.\n",
      "    cuda: Returns a copy of the Results object with all tensors on GPU memory.\n",
      "    to: Returns a copy of the Results object with tensors on a specified device and dtype.\n",
      "    new: Returns a new Results object with the same image, path, and names.\n",
      "    plot: Plots detection results on an input image, returning an annotated image.\n",
      "    show: Shows annotated results on screen.\n",
      "    save: Saves annotated results to file.\n",
      "    verbose: Returns a log string for each task, detailing detections and classifications.\n",
      "    save_txt: Saves detection results to a text file.\n",
      "    save_crop: Saves cropped detection images.\n",
      "    tojson: Converts detection results to JSON format.\n",
      "\n",
      "Examples:\n",
      "    >>> results = model(\"path/to/image.jpg\")\n",
      "    >>> for result in results:\n",
      "    ...     print(result.boxes)  # Print detection boxes\n",
      "    ...     result.show()  # Display the annotated image\n",
      "    ...     result.save(filename=\"result.jpg\")  # Save annotated image\n",
      "\u001b[1;31mInit docstring:\u001b[0m\n",
      "Initialize the Results class for storing and manipulating inference results.\n",
      "\n",
      "Args:\n",
      "    orig_img (numpy.ndarray): The original image as a numpy array.\n",
      "    path (str): The path to the image file.\n",
      "    names (Dict): A dictionary of class names.\n",
      "    boxes (torch.Tensor | None): A 2D tensor of bounding box coordinates for each detection.\n",
      "    masks (torch.Tensor | None): A 3D tensor of detection masks, where each mask is a binary image.\n",
      "    probs (torch.Tensor | None): A 1D tensor of probabilities of each class for classification task.\n",
      "    keypoints (torch.Tensor | None): A 2D tensor of keypoint coordinates for each detection.\n",
      "    obb (torch.Tensor | None): A 2D tensor of oriented bounding box coordinates for each detection.\n",
      "    speed (Dict | None): A dictionary containing preprocess, inference, and postprocess speeds (ms/image).\n",
      "\n",
      "Examples:\n",
      "    >>> results = model(\"path/to/image.jpg\")\n",
      "    >>> result = results[0]  # Get the first result\n",
      "    >>> boxes = result.boxes  # Get the boxes for the first result\n",
      "    >>> masks = result.masks  # Get the masks for the first result\n",
      "\n",
      "Notes:\n",
      "    For the default pose model, keypoint indices for human body pose estimation are:\n",
      "    0: Nose, 1: Left Eye, 2: Right Eye, 3: Left Ear, 4: Right Ear\n",
      "    5: Left Shoulder, 6: Right Shoulder, 7: Left Elbow, 8: Right Elbow\n",
      "    9: Left Wrist, 10: Right Wrist, 11: Left Hip, 12: Right Hip\n",
      "    13: Left Knee, 14: Right Knee, 15: Left Ankle, 16: Right Ankle"
     ]
    }
   ],
   "source": [
    "result[0]?"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "d2758070",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "image 1/1 c:\\Users\\27659\\Desktop\\\\\\\\ultralytics-8.3.86\\ultralytics\\assets\\bus.jpg: 640x480 4 persons, 1 bus, 43.9ms\n",
      "Speed: 4.7ms preprocess, 43.9ms inference, 1.9ms postprocess per image at shape (1, 3, 640, 480)\n",
      "ultralytics.engine.results.Boxes object with attributes:\n",
      "\n",
      "cls: tensor([5., 0., 0., 0., 0.], device='cuda:0')\n",
      "conf: tensor([0.9402, 0.8881, 0.8783, 0.8557, 0.6219], device='cuda:0')\n",
      "data: tensor([[3.8329e+00, 2.2936e+02, 7.9621e+02, 7.2843e+02, 9.4023e-01, 5.0000e+00],\n",
      "        [6.7103e+02, 3.9483e+02, 8.0981e+02, 8.7871e+02, 8.8809e-01, 0.0000e+00],\n",
      "        [4.7414e+01, 3.9958e+02, 2.3931e+02, 9.0420e+02, 8.7829e-01, 0.0000e+00],\n",
      "        [2.2306e+02, 4.0869e+02, 3.4447e+02, 8.6044e+02, 8.5569e-01, 0.0000e+00],\n",
      "        [2.1810e-02, 5.5609e+02, 6.8859e+01, 8.7237e+02, 6.2186e-01, 0.0000e+00]], device='cuda:0')\n",
      "id: None\n",
      "is_track: False\n",
      "orig_shape: (1080, 810)\n",
      "shape: torch.Size([5, 6])\n",
      "xywh: tensor([[400.0214, 478.8937, 792.3770, 499.0753],\n",
      "        [740.4194, 636.7723, 138.7805, 483.8829],\n",
      "        [143.3625, 651.8879, 191.8971, 504.6240],\n",
      "        [283.7664, 634.5627, 121.4037, 451.7459],\n",
      "        [ 34.4402, 714.2281,  68.8368, 316.2819]], device='cuda:0')\n",
      "xywhn: tensor([[0.4939, 0.4434, 0.9782, 0.4621],\n",
      "        [0.9141, 0.5896, 0.1713, 0.4480],\n",
      "        [0.1770, 0.6036, 0.2369, 0.4672],\n",
      "        [0.3503, 0.5876, 0.1499, 0.4183],\n",
      "        [0.0425, 0.6613, 0.0850, 0.2929]], device='cuda:0')\n",
      "xyxy: tensor([[3.8329e+00, 2.2936e+02, 7.9621e+02, 7.2843e+02],\n",
      "        [6.7103e+02, 3.9483e+02, 8.0981e+02, 8.7871e+02],\n",
      "        [4.7414e+01, 3.9958e+02, 2.3931e+02, 9.0420e+02],\n",
      "        [2.2306e+02, 4.0869e+02, 3.4447e+02, 8.6044e+02],\n",
      "        [2.1810e-02, 5.5609e+02, 6.8859e+01, 8.7237e+02]], device='cuda:0')\n",
      "xyxyn: tensor([[4.7319e-03, 2.1237e-01, 9.8298e-01, 6.7447e-01],\n",
      "        [8.2843e-01, 3.6558e-01, 9.9977e-01, 8.1362e-01],\n",
      "        [5.8536e-02, 3.6998e-01, 2.9545e-01, 8.3722e-01],\n",
      "        [2.7539e-01, 3.7842e-01, 4.2527e-01, 7.9670e-01],\n",
      "        [2.6925e-05, 5.1490e-01, 8.5011e-02, 8.0775e-01]], device='cuda:0')\n"
     ]
    }
   ],
   "source": [
    "results = model(\"ultralytics/assets/bus.jpg\")\n",
    "for result in results:\n",
    "    print(result.boxes)  # Print detection boxes\n",
    "    result.show()  # Display the annotated image\n",
    "    result.save(filename=\"result.jpg\")  # Save annotated image"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "bb7569f4",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "ultralytics.engine.results.Results object with attributes:\n",
       "\n",
       "boxes: ultralytics.engine.results.Boxes object\n",
       "keypoints: None\n",
       "masks: None\n",
       "names: {0: 'person', 1: 'bicycle', 2: 'car', 3: 'motorcycle', 4: 'airplane', 5: 'bus', 6: 'train', 7: 'truck', 8: 'boat', 9: 'traffic light', 10: 'fire hydrant', 11: 'stop sign', 12: 'parking meter', 13: 'bench', 14: 'bird', 15: 'cat', 16: 'dog', 17: 'horse', 18: 'sheep', 19: 'cow', 20: 'elephant', 21: 'bear', 22: 'zebra', 23: 'giraffe', 24: 'backpack', 25: 'umbrella', 26: 'handbag', 27: 'tie', 28: 'suitcase', 29: 'frisbee', 30: 'skis', 31: 'snowboard', 32: 'sports ball', 33: 'kite', 34: 'baseball bat', 35: 'baseball glove', 36: 'skateboard', 37: 'surfboard', 38: 'tennis racket', 39: 'bottle', 40: 'wine glass', 41: 'cup', 42: 'fork', 43: 'knife', 44: 'spoon', 45: 'bowl', 46: 'banana', 47: 'apple', 48: 'sandwich', 49: 'orange', 50: 'broccoli', 51: 'carrot', 52: 'hot dog', 53: 'pizza', 54: 'donut', 55: 'cake', 56: 'chair', 57: 'couch', 58: 'potted plant', 59: 'bed', 60: 'dining table', 61: 'toilet', 62: 'tv', 63: 'laptop', 64: 'mouse', 65: 'remote', 66: 'keyboard', 67: 'cell phone', 68: 'microwave', 69: 'oven', 70: 'toaster', 71: 'sink', 72: 'refrigerator', 73: 'book', 74: 'clock', 75: 'vase', 76: 'scissors', 77: 'teddy bear', 78: 'hair drier', 79: 'toothbrush'}\n",
       "obb: None\n",
       "orig_img: array([[[119, 146, 172],\n",
       "        [121, 148, 174],\n",
       "        [122, 152, 177],\n",
       "        ...,\n",
       "        [161, 171, 188],\n",
       "        [160, 170, 187],\n",
       "        [160, 170, 187]],\n",
       "\n",
       "       [[120, 147, 173],\n",
       "        [122, 149, 175],\n",
       "        [123, 153, 178],\n",
       "        ...,\n",
       "        [161, 171, 188],\n",
       "        [160, 170, 187],\n",
       "        [160, 170, 187]],\n",
       "\n",
       "       [[123, 150, 176],\n",
       "        [124, 151, 177],\n",
       "        [125, 155, 180],\n",
       "        ...,\n",
       "        [161, 171, 188],\n",
       "        [160, 170, 187],\n",
       "        [160, 170, 187]],\n",
       "\n",
       "       ...,\n",
       "\n",
       "       [[183, 182, 186],\n",
       "        [179, 178, 182],\n",
       "        [180, 179, 183],\n",
       "        ...,\n",
       "        [121, 111, 117],\n",
       "        [113, 103, 109],\n",
       "        [115, 105, 111]],\n",
       "\n",
       "       [[165, 164, 168],\n",
       "        [173, 172, 176],\n",
       "        [187, 186, 190],\n",
       "        ...,\n",
       "        [102,  92,  98],\n",
       "        [101,  91,  97],\n",
       "        [103,  93,  99]],\n",
       "\n",
       "       [[123, 122, 126],\n",
       "        [145, 144, 148],\n",
       "        [176, 175, 179],\n",
       "        ...,\n",
       "        [ 95,  85,  91],\n",
       "        [ 96,  86,  92],\n",
       "        [ 98,  88,  94]]], dtype=uint8)\n",
       "orig_shape: (1080, 810)\n",
       "path: 'c:\\\\Users\\\\27659\\\\Desktop\\\\大四实训\\\\环境搭建\\\\环境搭建\\\\ultralytics-8.3.86\\\\ultralytics\\\\assets\\\\bus.jpg'\n",
       "probs: None\n",
       "save_dir: None\n",
       "speed: {'preprocess': 4.742100005387329, 'inference': 43.92399999778718, 'postprocess': 1.8569000094430521}"
      ]
     },
     "execution_count": 15,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "result[0]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 16,
   "id": "b51ffe7c",
   "metadata": {},
   "outputs": [],
   "source": [
    "#检测结果中的物体类别字典\n",
    "cls_dict = result[0].names"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "988c9e3a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "'bus'"
      ]
     },
     "execution_count": 18,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "#通过访问字典的key值获取对应key值下的数值\n",
    "cls_dict[5]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 23,
   "id": "0032577b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "tensor([5., 0., 0., 0., 0.])\n"
     ]
    }
   ],
   "source": [
    "#先获取检测结果中的cls矩阵 cls是boxes类的成员,可以直接访问获取\n",
    "results = model(\"ultralytics/assets/bus.jpg\",verbose=False)\n",
    "cls_arr = results[0].boxes.cls.cpu()\n",
    "print(cls_arr)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 24,
   "id": "dce41cb9",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "tensor([5., 0., 0., 0., 0.], device='cuda:0')\n"
     ]
    }
   ],
   "source": [
    "#先获取检测结果中的cls矩阵 cls是boxes类的成员,可以直接访问获取\n",
    "results = model(\"ultralytics/assets/bus.jpg\",verbose=False)\n",
    "cls_arr = results[0].boxes.cls\n",
    "print(cls_arr)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 28,
   "id": "76d384ce",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[          5           0           0           0           0]\n"
     ]
    }
   ],
   "source": [
    "#将tensor矩阵转化为numpy矩阵\n",
    "import numpy as np\n",
    "cls_np_arr = cls_arr.detach().cpu().numpy()\n",
    "print(cls_np_arr)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 34,
   "id": "122880ba",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "bus\n",
      "person\n",
      "person\n",
      "person\n",
      "person\n"
     ]
    }
   ],
   "source": [
    "#可以遍历转化完成的cls矩阵,获取矩阵中的数据,让每个数据作为访问类别字典的key值,从而获取到具体的物体类别名称\n",
    "#计算cls矩阵的长度,作为遍历矩阵的循环轮数\n",
    "size = len(cls_np_arr)\n",
    "\n",
    "#物体类别字典\n",
    "cls_dict = results[0].names\n",
    "\n",
    "for i in range(size):\n",
    "    #逐一获取cls矩阵中的元素\n",
    "    key = int(cls_np_arr[i])\n",
    "    #print(key)\n",
    "    #通过key值访问字典,获取到物体类别名称\n",
    "    class_name = cls_dict[key]\n",
    "    print(class_name)"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "yolov11",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.10.18"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
