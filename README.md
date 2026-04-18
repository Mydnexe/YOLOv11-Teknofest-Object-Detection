# YOLOv11 Aviation Object Detection - TEKNOFEST 2026

## 🚀 Project Overview
This repository contains a high-performance, real-time object detection system developed in strict accordance with the **TEKNOFEST 2026 Aviation Artificial Intelligence Competition** technical specifications. The project leverages the **YOLOv11** architecture to achieve high-precision classification and localization from aerial imagery.

---

## 📊 Performance Metrics & Analysis
The model's training process and success rates have been analyzed based on the **mAP@0.5** criteria, which is the primary evaluation metric for the TEKNOFEST jury.

### 📈 Training & Success Curves
The progression of the model's loss reduction and the increase in mean Average Precision (mAP) are detailed in the charts below:

| Training Results (Metrics) | F1-Confidence Curve |
| :---: | :---: |
| ![Results](samples/results.png) | ![F1 Curve](samples/BoxF1_curve.png) |

### 🧠 Confusion Matrix
This technical analysis table demonstrates the model's ability to distinguish between classes and highlights the precision of its predictions:

![Confusion Matrix](samples/confusion_matrix.png)

---

## 🎯 Model Inference Samples
The following image illustrates how the model successfully identifies and classifies **VEHICLE (TASIT), HUMAN (INSAN), UAP, and UAI** classes with high confidence scores and precise bounding boxes during real-time tests.

![Sample Prediction](samples/val_batch0_pred.jpg)
*Figure 1: High-confidence object detection results on aerial imagery.*

---

## 📦 Dataset Distribution (Labels)
The distribution of the classes used in training and the density of the annotations are visualized below:

![Dataset Labels](samples/labels.jpg)

---

## 🛠️ Project Structure
* `Egit.py`: Main script for training the YOLOv11 model.
* `test.py`: Comprehensive script for mAP calculation and performance evaluation.
* `test_kareleri.py`: Inference testing script for individual frames.
* `data.yaml`: Dataset configuration aligned with competition class IDs.
* `samples/`: Directory containing the high-quality metrics and visual results showcased above.

## ⚙️ Installation & Usage
1. Clone the repository:
   ```bash
   git clone [https://github.com/Mydnexe/YOLOv11-Teknofest-Object-Detection.git](https://github.com/Mydnexe/YOLOv11-Teknofest-Object-Detection.git)
