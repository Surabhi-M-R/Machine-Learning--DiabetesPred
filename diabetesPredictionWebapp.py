# -*- coding: utf-8 -*-
"""
Created on Thu Dec  4 02:02:11 2025

@author: Surabhi M R
"""

import numpy as np
import pickle
import streamlit as st

loaded_model = pickle.load(open('C:/Users/Surabhi M R/Downloads/Deploying ML/tarined_model.sav','rb'))

#creatinng a function for predictions

def diabetes_prediction(input_data):
     
    input_data_as_numpy_array = np.asarray(input_data)
    input_data_reshaped = input_data_as_numpy_array.reshape(1,-1)

    prediction = loaded_model.predict(input_data_reshaped)

    print(prediction)
    if prediction[0] == 0:
        return 'The person is not diabetic'
    else:
        return 'The person is diabetic'


def main():
    # giving  a title for the webpage 
    st.title('Diabetes Prediction Web app')
    #,,Age
    Pregnancies=st.text_input('Number of pregnancies')
    Glucose=st.text_input('Glucose Level')
    BloodPressure=st.text_input('Blood pressure')
    SkinThickness=st.text_input('skin Thickness')
    Insulin=st.text_input('insulin level')
    BMI=st.text_input('BMI value')
    DiabetesPedigreeFunction=st.text_input('DiabetesPedigreeFunction')
    Age=st.text_input('Age')
    diagnosis=''
    
    if st.button('Diabetes Test Result'):
        diagnosis=diabetes_prediction([Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age])
    
    st.success(diagnosis)
    
    
if __name__=='__main__':
    main()

    


    
