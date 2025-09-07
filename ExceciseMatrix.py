import numpy as np

x = np.random.randint(8, 20, size=(3, 3))

print('ماتریس:', x)
print('مجموع:', x.sum())
print('میانگین:', x.mean())
print('کمینه:', x.min())
print('بیشینه:', x.max())


# سطر دوم (ایندکس 1)
print('سطر دوم:', x[1])

# ستون سوم (ایندکس 2)
print('ستون سوم:', x[:, 2])