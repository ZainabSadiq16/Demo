import numpy as np

np.random.seed(42)
Users = 5
Days = 7
Steps = np.random.randint(3000, 15000, size=(Users, Days))
Heart_Rate = np.random.randint(60, 120, size=(Users, Days))
Sleep_hours = np.random.randint(4, 9, size=(Users, Days))
Weight = np.random.randint(50, 100, size=(Users, 1))
Height = np.random.randint(150, 190, size=(Users, 1))
Height_m = Height / 100
Bmi = Weight / (Height_m ** 2)
Avg_Steps = np.mean(Steps, axis=1)
Avg_hr = np.mean(Heart_Rate, axis=1)
Avg_Sleep = np.mean(Sleep_hours, axis=1)
Z_scores = (Avg_hr - np.mean(Avg_hr)) / np.std(Avg_hr)
Anomalies = np.where(np.abs(Z_scores) > 1.5)[0]

for i in range(Users):
    print(f"User {i+1}: Avg Steps={Avg_Steps[i]:.0f}, Avg HR={Avg_hr[i]:.1f}, Avg Sleep={Avg_Sleep[i]:.1f}, BMI={Bmi[i][0]:.1f}")
print("Anomalous user indices (1-based):", (Anomalies + 1).tolist())
