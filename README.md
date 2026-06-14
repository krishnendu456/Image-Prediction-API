# 🖼️ Image Prediction API

A Deep Learning based Image Classification API built using TensorFlow, Convolutional Neural Networks (CNN), and FastAPI.

The API accepts an image as input, processes it using a trained CNN model, and returns the predicted class along with a confidence score.

---

# 🚀 Features

- Image Classification using CNN
- REST API built with FastAPI
- Interactive Swagger Documentation
- Image Upload Support
- JSON Prediction Response
- Confidence Score Output
- CIFAR-10 Dataset Based Model
- Lightweight and Easy to Use

---

# 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- FastAPI
- Uvicorn
- NumPy
- Pillow (PIL)
- Deep Learning
- Computer Vision

---

## 📂 Project Structure

```text
Image-Prediction-API/
│
├── model/
│   └── image_classifier.h5
│
├── screenshots/
│   ├── api_docs.png
│   └── prediction_result.png
│
├── src/
│   ├── train.py
│   └── app.py
│
├── requirements.txt
│
└── README.md
```

### Folder Description

- **model/** → Stores the trained CNN model.
- **screenshots/** → Contains project screenshots used in the README.
- **src/train.py** → Script used to train the image classification model.
- **src/app.py** → FastAPI application for image prediction.
- **requirements.txt** → List of project dependencies.
- **README.md** → Project documentation.

# 🎯 Dataset

The model is trained using the CIFAR-10 dataset.

Supported Classes:

- Airplane
- Automobile
- Bird
- Cat
- Deer
- Dog
- Frog
- Horse
- Ship
- Truck

---

# ⚙️ Installation

## Clone Repository

```bash
git clone <your-repository-url>
cd Image-Prediction-API
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🧠 Model Training

Train the CNN model:

```bash
python src/train.py
```

After training, the model is saved as:

```text
model/image_classifier.h5
```

---

# ▶️ Run the API

Start the FastAPI server:

```bash
uvicorn src.app:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 📡 API Endpoints

## Home Endpoint

### GET /

Response:

```json
{
  "message": "Image Classification API Running"
}
```

---

## Prediction Endpoint

### POST /predict

Upload an image file and receive the predicted class.

Example Response:

```json
{
  "prediction": "dog",
  "confidence": 0.6567
}
```

---

## 📸 Screenshots

### API Documentation

![API Documentation](screenshots/api_docs.png)

### Prediction Result

![Prediction Result](screenshots/prediction_result.png)

# 🔄 Workflow

```text
Image Upload
      ↓
Image Preprocessing
      ↓
CNN Model Prediction
      ↓
Class Identification
      ↓
JSON Response
```

---

# 📈 Future Improvements

- Transfer Learning using ResNet50
- MobileNet Integration
- Higher Accuracy Models
- Top-3 Predictions
- Web Interface using Streamlit
- Cloud Deployment
- Support for More Classes

---

# 🎓 Learning Outcomes

This project helped in understanding:

- Convolutional Neural Networks (CNN)
- Image Classification
- Deep Learning Workflows
- FastAPI Development
- REST API Design
- Model Deployment Concepts
- Computer Vision Fundamentals

---

# 👨‍💻 Author

**Krishnendu M V**

B.Tech Student | AI & Machine Learning Enthusiast

GitHub:
https://github.com/krishnendu456

---

# 📜 License

This project is developed for educational and learning purposes.