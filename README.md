# 🌿 Potato Disease Detection using Deep Learning

An AI-powered system that detects diseases in potato plants (leaf and tuber) using image classification and deep learning techniques.

---

## 📌 Overview

Potato crops are highly susceptible to diseases that can significantly reduce yield and quality. Traditional disease detection relies on manual inspection, which is slow and error-prone.

This project provides an automated, efficient, and accurate solution using computer vision and deep learning to identify diseases from images.

---

## 🚀 Features

- Detects diseases in potato leaves and tubers
- Supports image upload and real-time capture
- Provides prediction with confidence score
- Generates treatment recommendations
- Maintains history of predictions
- Fast and user-friendly interface

---

## 🧠 Methodology

The system uses Convolutional Neural Networks (CNNs) for classification:

- InceptionV3 → Leaf disease detection  
- EfficientNet-B3 → Tuber disease detection  

### Workflow

1. Input image (upload or camera)
2. Image preprocessing (resize, normalization)
3. Model selection (leaf/tuber)
4. Prediction using trained CNN model
5. Output disease label with confidence score
6. Display recommendations and store results

---

## 📊 Performance

| Model            | Task              | Accuracy |
|------------------|------------------|----------|
| InceptionV3      | Leaf Detection   | 94.58%   |
| EfficientNet-B3  | Tuber Detection  | 98.76%   |

---

## 🛠️ Tech Stack

- Python  
- TensorFlow, Keras  
- OpenCV, NumPy, scikit-learn  
- Streamlit  
- SQLite / MySQL  

---

## 📁 Project Structure

potato-disease-detection/
│
├── models/              
├── about.py            
├── app.py                              
├── requirements.txt     
└── README.md            

---

## ⚙️ Installation

git clone https://github.com/tejashkr-19/Potato_plant_disease_detection.git  
cd potato-disease-detection  
pip install -r requirements.txt  
streamlit run app.py  

---

## 💻 Usage

1. Run the application  
2. Upload or capture an image  
3. Select detection type  
4. View prediction and recommendations  

---

## 🔮 Future Enhancements

- Mobile app deployment  
- Offline support using TensorFlow Lite  
- Disease severity classification  
- Real-time object detection  
- Larger dataset  

---

## 📄 License

This project is for educational and research purposes.

---

## ⭐ Contributing

Contributions are welcome. Fork the repository and submit a pull request.
