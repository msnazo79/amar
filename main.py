import numpy as np
import statistics as stats

data = [12, 15, 14, 10, 18, 20, 10, 14, 13, 17]

# میانگین
mean = np.mean(data)

# میانه
median = np.median(data)

# مد
mode = stats.mode(data)

# واریانس
variance = np.var(data)

# انحراف معیار
std_dev = np.std(data)

print("میانگین:", mean)
print("میانه:", median)
print("مد:", mode)
print("واریانس:", variance)
print("انحراف معیار:", std_dev)
