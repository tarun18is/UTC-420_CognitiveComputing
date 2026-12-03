
import pandas as pd
import numpy as np

# Creating the dataframe
data = {
    'Interval': [1, 2, 3, 4, 5, 6, 7, 8],
    'CPU_Usage': [35, 42, 85, 90, 45, 50, 55, 88],
    'Status': ['Up', 'Up', 'Down', 'Down', 'Up', 'Up', 'Up', 'Down']
}

df = pd.DataFrame(data)
print(df)


# a) Mean and standard deviation
mean = df['CPU_Usage'].mean()
std = df['CPU_Usage'].std()

print("\nMean:", mean)
print("Standard Deviation:", std)


# b) CPU usage to NumPy array
cpu = np.array(df['CPU_Usage'])

above_mean = cpu[cpu > mean]

print("\nCPU usage above mean:", above_mean)
print("Count:", above_mean.size)


# c) Interval with maximum CPU usage
highest = df['CPU_Usage'].max()

print("\nInterval with highest CPU usage:")
print(df[df['CPU_Usage'] == highest][['Interval', 'CPU_Usage', 'Status']])


# d) Status change
df['Change'] = df['Status'] != df['Status'].shift(1)
df.loc[0, 'Change'] = False

print("\nIntervals where status changes:")
print(df[df['Change']][['Interval', 'Status']])


# e) Streak IDs
df['Streak_ID'] = df['Change'].cumsum() + 1

# Average CPU usage of each streak
avg = df.groupby('Streak_ID')['CPU_Usage'].mean()

print("\nAverage CPU usage of each streak:")
print(avg)

# Highest average
best = avg.idxmax()

print("\nStreak with highest average CPU usage:")
print("Streak ID:", best)
print("Average CPU Usage:", avg.max())
