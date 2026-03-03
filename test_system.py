import numpy as np
from src.predict import predict_sample

# Create a dummy sample with correct number of features
# Replace 123 with your actual number of features (check X_train.shape)

sample = np.random.rand(1, 123)  

result = predict_sample(sample)

print("Prediction Result:")
print(result)