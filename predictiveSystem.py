import numpy as np
import pickle 

# loading the saved model
loaded_model = pickle.load(open('C:/Users/Surabhi M R/Downloads/Deploying ML/tarined_model.sav','rb'))

# making a predictive system
input_data = (8,151,78,32,210,42.9,0.516,36)
input_data_as_numpy_array = np.asarray(input_data)
input_data_reshaped = input_data_as_numpy_array.reshape(1,-1)

prediction = loaded_model.predict(input_data_reshaped)

print(prediction)
if prediction[0] == 0:
    print('The person is not diabetic')
else:
    print('The person is diabetic')
