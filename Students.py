import numpy as np

# نمرات ۴ دانش‌آموز در ۳ درس
scores = np.array([
    [17, 16, 19],  # دانش‌آموز ۱
    [16, 19, 15],  # دانش‌آموز ۲
    [18, 16, 20],  # دانش‌آموز ۳
    [19, 16, 17]   # دانش‌آموز ۴
])

# میانگین هر دانش‌آموز (محور ۱ → میانگین هر ردیف)
student_means = scores.mean(axis=1)

# میانگین هر درس (محور ۰ → میانگین هر ستون)
subject_means = scores.mean(axis=0)

print("میانگین هر دانش‌آموز:", student_means)
print("میانگین هر درس:", subject_means)