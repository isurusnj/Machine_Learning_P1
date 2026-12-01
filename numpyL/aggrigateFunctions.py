import numpy as np

array = np.array([[1,2,3,4,5],
                  [6,7,8,9,10]])

print(np.sum(array))
print(np.mean(array))
print(np.shape(array))
print(np.std(array))


data = np.array([10, 20, 30, 40, 500])

print(np.mean(data))

sum = np.sum(data)

avg = sum/5
print(avg)

aa = np.array([1,3,5,2,6,7,8])

print(np.median(aa))

data = np.array([10, 20, 30, 40,80,90])

print(np.median(data))

print(np.std(data))