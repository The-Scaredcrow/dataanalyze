import diagram
from data import create_data 

data_list = create_data()

print("amount of points in res:", len(data_list))
print("Första tio värdena:", data_list[:10])


from data import create_data
from diagram import visa_histogram
data = create_data()
print("Antal värden:", len(data))
print("Första tio värdena:", data[:10])
visa_histogram(data)
