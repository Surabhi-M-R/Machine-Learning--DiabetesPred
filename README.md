# Diabetes Prediction Web Application

This project is a machine learning-powered web application that predicts the likelihood of diabetes based on several health metrics. It uses a trained Support Vector Machine (SVM) model and a Streamlit interface for user interaction.

## 🚀 Quick Start

### 1. Prerequisites
Ensure you have Python installed on your system. You will also need the following libraries:
- `numpy`
- `streamlit`
- `scikit-learn`

### 2. Installation
Open your terminal or command prompt and run:
```bash
pip install -r requirements.txt
```

### 3. Running the App
To start the web application, navigate to the project folder and run:
```bash
streamlit run diabetesPredictionWebapp.py
```

### 4. Running the Console Predictor
To run a quick test in the console:
```bash
python predictiveSystem.py
```

## 🔄 User Journey

```mermaid
graph TD
    Start([Start App]) --> Input[User Enters Health Metrics]
    Input --> Click{Click Test Result}
    Click --> Predict[Model Analyzes Data]
    Predict --> Result{Diagnosis Result}
    Result -- 0 --> Healthy[✅ The person is not diabetic]
    Result -- 1 --> Diabetic[⚠️ The person is diabetic]
```

## 📊 Sample Output & Depiction

When you run the web app and enter the required details (Pregnancies, Glucose, etc.), the application will:
1. **Process the Data**: It takes your inputs and converts them into a format the model understands.
2. **Predict**: The loaded model (`tarined_model.sav`) analyzes the data.
3. **Display Result**: 
   - If the model predicts a `0`, the app displays: ✅ **"The person is not diabetic"**
   - If the model predicts a `1`, the app displays: ⚠️ **"The person is diabetic"**

### Console Example:
```text
[0]
The person is not diabetic
```

## 📂 Project Structure

```text
📦 Deploying ML
 ┣ 📜 diabetesPredictionWebapp.py  # 🌐 Streamlit Web Interface
 ┣ 📜 predictiveSystem.py          # 💻 Console Prediction Script
 ┣ 📜 tarined_model.sav            # 🧠 Trained SVM Model
 ┣ 📜 requirements.txt             # 📋 Dependencies
 ┣ 📜 README.md                    # 📖 Project Overview
 ┗ 📜 ARCHITECTURE.md              # 🏗️ Technical Details
```
