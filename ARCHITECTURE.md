# Architecture Overview

This document describes the technical architecture of the Diabetes Prediction system.

## 🏗️ System Components

```mermaid
graph TD
    subgraph Presentation_Layer [Presentation Layer]
        UI[Streamlit Web App]
        CLI[Console Script]
    end

    subgraph Logic_Layer [Inference & Logic Layer]
        Fn[diabetes_prediction function]
        NP[NumPy Pre-processing]
    end

    subgraph Data_Layer [Data & Storage Layer]
        Model[(tarined_model.sav - Pickle)]
    end

    UI --> NP
    CLI --> NP
    NP --> Fn
    Fn --> Model
    Model --> Fn
    Fn --> UI
    Fn --> CLI
```

The application follows a simple three-tier architecture:

### 1. Data Processing Layer
- **Input**: User-provided health metrics (Pregnancies, Glucose, Blood Pressure, Skin Thickness, Insulin, BMI, Diabetes Pedigree Function, Age).
- **Transformation**: Data is converted into a NumPy array and reshaped to (1, -1) to match the model's expected input dimensions.

### 2. Inference Layer (ML Model)
- **Model**: A serialized Scikit-learn model saved as `tarined_model.sav`. 
- **Mechanism**: Pickle-based deserialization.
- **Logic**: The model outputs a binary classification:
  - `0`: Negative for Diabetes.
  - `1`: Positive for Diabetes.

### 3. Presentation Layer (Streamlit)
- **Web UI**: Built using Streamlit for rapid prototyping.
- **Interactivity**: Provides text input fields and a button to trigger the prediction.

## 🔄 Data Flow
```mermaid
graph LR
    A[User Input] --> B[Streamlit UI]
    B --> C[NumPy Transformation]
    C --> D[ML Model Inference]
    D --> E[Result Display]
```

## 🛠️ Internal Workings
The `diabetes_prediction` function in `diabetesPredictionWebapp.py` acts as the primary controller, bridging the UI and the ML model.

> [!IMPORTANT]
> The scripts currently use absolute paths for loading the model. Ensure the `tarined_model.sav` file is located in the expected directory as defined in the scripts.
