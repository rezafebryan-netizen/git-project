import numpy as np

celcius = np.array([30.5, 31.2, 29.8, 32.0, 33.1, 31.7, 30.0, 29.5, 32.3, 33.0])

farenheit = (celcius * 9/5) + 32

print("Suhu dalam Celcius: ", celcius)
print("Suhu dalam Farenheit", farenheit)
