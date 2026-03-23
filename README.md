# Tomato Disease Detection

A machine learning-powered web application for detecting tomato plant diseases using image classification. The system can identify Early Blight, Late Blight, and Healthy tomato leaves.

## Features

- **Image Upload**: Upload tomato leaf images for disease detection
- **Real-time Prediction**: Get instant classification results with confidence scores
- **Web Interface**: Simple and intuitive Bootstrap-based frontend
- **REST API**: FastAPI backend for easy integration
- **Machine Learning Model**: TensorFlow-based CNN model trained on tomato disease dataset

## Project Structure

```
tomatodisease/
├── api/
│   ├── main.py              # FastAPI application
│   └── requirements.txt     # Python dependencies
├── frontend/
│   └── base.html           # Web interface
├── model/
│   └── tomato_disease_model_v1.0.h5  # Trained ML model
└── Training/
    └── training.ipynb      # Model training notebook
```

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory

2. **Install Python dependencies**:
   ```bash
   cd api
   pip install -r requirements.txt
   ```

3. **Ensure the model file is in place**:
   The trained model `tomato_disease_model_v1.0.h5` should be located in the `model/` directory.

## Usage

1. **Start the server**:
   ```bash
   cd api
   python main.py
   ```
   The server will start on `http://localhost:8000`

2. **Open your browser** and navigate to `http://localhost:8000`

3. **Upload an image** of a tomato leaf using the web interface

4. **View results**: The system will classify the image as one of:
   - Early Blight
   - Late Blight
   - Healthy

## API Endpoints

- `GET /` - Serves the main web interface
- `GET /startup` - Health check endpoint
- `POST /predict` - Image classification endpoint
  - Accepts: Image file upload
  - Returns: JSON with predicted class and confidence score

## Model Details

- **Framework**: TensorFlow/Keras
- **Architecture**: Convolutional Neural Network (CNN)
- **Classes**: 3 (Early Blight, Late Blight, Healthy)
- **Input**: RGB images of tomato leaves
- **Output**: Disease classification with confidence score

## Training

The model was trained using the notebook in `Training/training.ipynb`. The training process includes:
- Data preprocessing
- Model architecture definition
- Training and validation
- Model evaluation and saving

## Technologies Used

- **Backend**: FastAPI, Python
- **Machine Learning**: TensorFlow, Keras, NumPy, PIL
- **Frontend**: HTML, Bootstrap, JavaScript
- **Server**: Uvicorn

## Requirements

- Python 3.7+
- TensorFlow 2.x
- FastAPI
- Uvicorn
- PIL (Pillow)
- NumPy

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source. Please check the license file for details.

## Disclaimer

This tool is for educational and informational purposes only. Always consult with agricultural experts for professional disease diagnosis and treatment recommendations.