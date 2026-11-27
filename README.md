# 🌱 Crop Disease Detection Using Deep Learning

## 📌 Project Overview

Crop Disease Detection is a deep learning-based image classification project designed to identify diseases affecting crop leaves.

Farmers may find it difficult to identify plant diseases through visual inspection, especially when professional agricultural guidance is not readily available. Early identification of crop diseases can help farmers take appropriate preventive measures and reduce potential crop losses.

To address this problem, we developed an image classification system using Deep Learning techniques to classify crop leaf images into their corresponding disease categories.

## 🎯 Objectives

- Identify crop diseases from leaf images.
- Develop an automated image classification system.
- Compare the performance of different deep learning and machine learning approaches.
- Explore CNN and transfer learning techniques for crop disease classification.
- Support early disease identification through image-based predictions.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | TensorFlow, Keras |
| Image Processing | OpenCV |
| Numerical Computing | NumPy |
| Data Visualization | Matplotlib |
| Machine Learning | Scikit-learn |
| Dataset | Kaggle |

## 📂 Dataset

**Dataset:** [20K Multi-Class Crop Disease Images](https://www.kaggle.com/datasets/jawadali1045/20k-multi-class-crop-disease-images)

The dataset contains crop leaf images belonging to multiple disease categories.

The dataset is downloaded using the KaggleHub library.

```python
import kagglehub

path = kagglehub.dataset_download(
    "jawadali1045/20k-multi-class-crop-disease-images"
)

print("Dataset path:", path)
```

## 🧠 Models Implemented

We implemented and explored three different approaches:

### 1. Convolutional Neural Network (CNN)

- Developed a custom CNN architecture.
- Used convolutional layers to extract image features.
- Applied ReLU activation and Max Pooling.
- Used Dropout to help reduce overfitting.
- Used Softmax activation for multi-class classification.

### 2. Artificial Neural Network (ANN)

- Converted images into flattened numerical arrays.
- Used multiple fully connected layers.
- Applied ReLU activation and Dropout.
- Used Softmax for classification.

### 3. VGG16 (Transfer Learning)

- Used the pretrained VGG16 model with ImageNet weights.
- Removed the original classification head.
- Froze the pretrained convolutional layers.
- Added custom fully connected classification layers.
- Used the model for multi-class crop disease classification.

## ⚙️ Project Workflow

1. Dataset collection and downloading.
2. Image loading and preprocessing.
3. Dataset organization into training, validation and testing folders.
4. Image resizing to 224 × 224 pixels.
5. Exploratory data visualization.
6. Model development using CNN, ANN and VGG16.
7. Model training and validation.
8. Performance comparison using accuracy and loss.
9. Testing and predicting diseases from new leaf images.

## 📁 Repository Structure

```text
Crop-Disease-Detection/
│
├── notebooks/
│   └── dlproject.ipynb
│
├── src/
│   └── dataset.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Crop-Disease-Detection.git
```

### Step 2: Navigate to the Project

```bash
cd Crop-Disease-Detection
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the Dataset

Run the dataset download script:

```bash
python src/dataset.py
```

Make sure the dataset paths in the notebook match the downloaded dataset directory.

### Step 5: Run the Notebook

Open the notebook using Jupyter:

```bash
jupyter notebook
```

Open `dlproject.ipynb` and execute the cells sequentially.

## 📊 Model Evaluation

The implemented models are explored and compared using:

- Training Accuracy
- Validation Accuracy
- Training Loss
- Validation Loss

Visualization graphs are used to understand model performance and compare the learning behaviour of CNN, ANN and VGG16.

*Actual evaluation results can be added here after confirming the final experimental results.*

## 🔮 Future Enhancements

- Develop a web application using Flask.
- Allow users to upload crop leaf images for disease prediction.
- Display disease descriptions and symptoms.
- Provide suitable fertilizer and prevention recommendations.
- Improve prediction performance using additional datasets and model optimization.
- Develop a user-friendly interface for farmers.

## 👩‍💻 Project Information

**Project Title:** Crop Disease Detection Using Deep Learning

**Domain:** Artificial Intelligence and Deep Learning

**Role:** Team Lead

**Primary Focus:** Image Classification and Transfer Learning

## 📜 Acknowledgements

We acknowledge the dataset contributors on Kaggle for providing the crop disease image dataset used in this project.

---

⭐ If you find this project useful, consider giving this repository a star!
