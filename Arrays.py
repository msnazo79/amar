import numpy as np

# آرایه یک‌بعدی
arr1 = np.array([1, 2, 3, 4, 5])

# آرایه دوبعدی (ماتریس)
arr2 = np.array([[1, 2, 3], [4, 5, 6]])

print(arr1)
print(arr2)

print("شکل آرایه:", arr2.shape)   # تعداد سطر و ستون
print("ابعاد آرایه:", arr2.ndim) # بعد آرایه
print("نوع داده‌ها:", arr2.dtype)
print("تعداد عناصر:", arr2.size)

print(np.zeros((2,3)))    # آرایه صفرها
print(np.ones((3,3)))     # آرایه یک‌ها
print(np.eye(3))          # ماتریس همانی (Identity Matrix)
print(np.arange(0,10,2))  # آرایه با فاصله ثابت
print(np.linspace(0,1,5)) # ۵ عدد بین ۰ تا ۱

a = np.array([10, 20, 30, 40])
b = np.array([1, 2, 3, 4])

print(a + b)   # جمع
print(a - b)   # تفریق
print(a * b)   # ضرب
print(a / b)   # تقسیم
print(np.sqrt(a))  # جذر
print(np.exp(b))   # نمایی
print(np.log(a))   # لگاریتم

arr = np.array([10,20,30,40,50])
print(arr[0])     # عنصر اول
print(arr[-1])    # عنصر آخر
print(arr[1:4])   # برش از عنصر دوم تا چهارم
