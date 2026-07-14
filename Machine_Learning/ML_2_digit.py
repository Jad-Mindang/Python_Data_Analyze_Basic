import sklearn
from sklearn import datasets
import pylab
import matplotlib.pyplot as plt

digit_datasets = datasets.load_digits()

# print(digit_datasets.keys())
# dict_keys(['data', 'target', 'frame', 'feature_names', 'target_names', 'images', 'DESCR'])

print(digit_datasets["DESCR"])    #detail descirption
# print(digit_datasets.images[0])
# print(digit_datasets.images[0].shape)

# plt.imshow(digit_datasets.images[0],cmap=plt.get_cmap("gray"))
# plt.show()