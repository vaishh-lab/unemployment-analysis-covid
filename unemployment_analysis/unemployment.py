import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("unemployment.csv")

# Remove null values
df.dropna(inplace=True)

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# ----- Line Chart: Unemployment Over Time -----
plt.figure()
plt.plot(df['Date'], df['Estimated Unemployment Rate (%)'])
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.title("Unemployment Trend Over Time")
plt.show()

# ----- Bar Chart: State-wise Average Unemployment -----
state_data = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean()

plt.figure()
state_data.plot(kind='bar')
plt.title("Average Unemployment Rate by State")
plt.ylabel("Unemployment Rate (%)")
plt.show()

# ----- Covid Impact -----
before_covid = df[df['Date'] < '2020-03']
during_covid = df[df['Date'] >= '2020-03']

print("Before Covid Avg Unemployment:",
      before_covid['Estimated Unemployment Rate (%)'].mean())

print("During Covid Avg Unemployment:",
      during_covid['Estimated Unemployment Rate (%)'].mean())