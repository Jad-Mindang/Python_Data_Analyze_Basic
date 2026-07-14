import sklearn
from sklearn import datasets
import pylab
import matplotlib.pyplot as plt
from scipy.io import loadmat

mnist_raw = loadmat(r"D:\PythonStudy\Machine_Learning\mnist-original.mat")
print(mnist_raw.keys())
print(mnist_raw["data"].shape)

mnist = {
    "data":mnist_raw["data"].T,
    "target": mnist_raw["label"][0]
}

print(mnist["data"])
print(mnist["target"])

x=mnist["data"]
y=mnist["target"]

number = x[15000]
number_image = number.reshape(28,28)
print(y[15000])

plt.imshow(number_image,
           cmap=plt.cm.binary,
           interpolation="nearest")
plt.show()