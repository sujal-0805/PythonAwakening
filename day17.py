import numpy as np
sheet = np.array( [ [70, 80, 90] , [60, 75, 85] , [88, 92, 79] , [55 , 65 , 70] ] )
print(sheet.shape)
print(sheet.mean(axis = 0))
print(sheet.mean(axis = 1))
print(sheet[2])
print(sheet[:,1])
print((sheet>80).sum())
