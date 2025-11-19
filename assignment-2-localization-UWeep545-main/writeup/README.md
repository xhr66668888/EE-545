# Project 2: Localization [![tests](../../../badges/submit-proj2/pipeline.svg)](../../../pipelines/submit-proj2/latest)

**1.** In Figure 2, the car moves with a smaller velocity and for a shorter duration, which causes less cumulative motion noise. Since the total traveled distance is shorter, uncertainty in both translation and rotation remains small, leading to more particles staying close to the mean (within 10 cm). In contrast, Figure 3 uses a higher velocity and a longer motion duration, so the noise introduced in each time step accumulates over time. This amplifies uncertainty, making the particle cloud more dispersed and reducing the number of particles within 10 cm of the mean.  

**2.** Below are the three stages of my motion model tuning for the control *(v, δ, dt) = (3.0, 0.4, 0.5)*.  
Each figure shows how the noise parameters affect the particle spread and motion trajectory.

---
### mm1.png — Default Parameters
<img width="320" height="268" alt="image" src="https://github.com/user-attachments/assets/cc57f0e3-f31d-4807-9ce1-295a9e1853a3" />

**Parameters:**  
vel_std: 0.05  
delta_std: 0.5  
x_std: 0.05  
y_std: 0.05  
theta_std: 0.05     
**Observation:** Particles are moderately spread and follow a clear curved path. This represents the baseline motion model with moderate noise and stable kinematics.

---
### mm2.png — Increased Noise
<img width="320" height="268" alt="image" src="https://github.com/user-attachments/assets/b0f6f9bf-f508-4145-83b7-ff354850fa11" />

**Parameters:**   
vel_std: 0.10  
delta_std: 0.8  
x_std: 0.10  
y_std: 0.10  
theta_std: 0.10  
**Observation:** Particles are more scattered and deviate significantly from the mean trajectory. The curve becomes wider, representing the accumulation of uncertainty when velocity and steering noise are higher. This demonstrates how increasing noise amplifies uncertainty in robot motion.

---
### mm3.png — Tuned Final Parameters
<img width="320" height="268" alt="image" src="https://github.com/user-attachments/assets/0015b268-9d25-45cd-8c0d-ef0cac15926c" />

**Parameters:**   
vel_std: 0.02  
delta_std: 0.2  
x_std: 0.02  
y_std: 0.02  
theta_std: 0.02  
**Observation:** Particles are tightly clustered and closely follow the expected motion path. The result is smoother and more realistic, closely matching the physical MuSHR car’s motion behavior. This final tuning achieves a balance between realism and stability.


**3.** The drawbacks of he sensor model’s conditional independence assumption includes:
   1. The assumption overestimates the amount of new information contributed by each beam.
   2. Some real world effects such as reflection could cause model mismatch, because single beam model can underweight or overweight certain readings.
   3. The likelihood could become overly sharp due to multiplying many correlated probabilities.
   
  Some ways to mitigate these drawbacks:
   1. Implement subsampling, which reduces the amount of correlated probabilities being multiplied
   2. Normalizes the likelihoods
   3. When laser data is inconsistent, downweight the sensor model's influence



**4.** Sensor Model Tuning (sm1–sm3)
Note: Mixture weights sum to 1 (z_hit + z_short + z_max + z_rand = 1). hit_std controls the width of the Gaussian hit peak around the expected range z∗z^*z∗.

<img width="550" height="300" alt="sm1" src="https://github.com/user-attachments/assets/da65e4a5-bdb4-4ab1-829a-ef7aae07831c" />
sm1.png — Baseline

Parameters:
z_hit: 0.65, z_short: 0.20, z_max: 0.05, z_rand: 0.10, hit_std: 1.00
Observation: Broad hit peak at z∗z^*z∗; mild short tail to the left; small spike at zmaxz_\text{max}zmax​; low uniform noise floor.

<img width="550" height="300" alt="sm2" src="https://github.com/user-attachments/assets/ec57dbb1-5993-4f32-b93f-35a228aea26a" />
sm2.png — More Short/Occlusions

Parameters:
z_hit: 0.55, z_short: 0.30, z_max: 0.05, z_rand: 0.10, hit_std: 0.25
Observation: Sharper, narrower hit peak; noticeably stronger short component left of z∗z^*z∗ (models early returns/occlusions); zmaxz_\text{max}zmax​ spike remains weak.

<img width="550" height="300" alt="sm3" src="https://github.com/user-attachments/assets/556a014d-0ad7-4754-9169-00637cfe48ec" />
sm3.png — More Random + Max-Range

Parameters:
z_hit: 0.55, z_short: 0.05, z_max: 0.25, z_rand: 0.15, hit_std: 0.35
Observation: Tall spike at zmaxz_\text{max}zmax​ (range-limit hits); higher uniform noise floor; hit peak is wider/lower; minimal short component.


**5.**  This plot shows the sensor model likelihood over the maze_0 map for the robot located at (-9.6, 0.0, -2.5). Each pixel represents the likelihood of the robot being at that location given the laser scan at the specified pose. Darker regions indicate low likelihood, while lighter areas indicate higher likelihood. The likelihood is highest around positions consistent with nearby walls observed in the scan and significantly lower in areas where the expected laser readings do not match the map structure.  
<img width="250" height="280" alt=" maze_0" src="https://github.com/user-attachments/assets/bdce4e0e-fe4a-4746-bf08-032d5b6674b1" />

**6.**
<img width="502" height="995" alt="Screenshot from 2025-10-29 04-21-06" src="https://github.com/user-attachments/assets/88657993-9e96-4e5b-9c1a-18eb79f6827c" />



**7.** 
https://github.com/user-attachments/assets/c1879696-1df1-4d16-8a17-b39033a55455





