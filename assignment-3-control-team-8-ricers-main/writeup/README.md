# Project 3: Control [![tests](../../../badges/submit-proj3/pipeline.svg)](../../../pipelines/submit-proj3/latest)

**1.** Varying the $K_p$ gain showed a tradeoff between responsiveness and stability. A $K_p$ value that was too high made the controller react very aggressively to the cross-track error. This caused big oscillations around the path and the steering was unstable, especially on turns. On the other hand, a $K_p$ value that was too low made the controller sluggish. The car was slow to correct its error and followed the path with a large steady-state error. It often cut corners because it could not react fast to the curve.

**2.** My tuning process for the PD controller was to tune $K_p$ and $K_d$ sequentially. First, I set $K_d$ to 0 and I increased $K_p$ to find a value that made the controller responsive. I increased it until the car's tracking became aggressive and started to oscillate. With this $K_p$ value, I then began to increase the $K_d$ gain. The $K_d$ term helped to dampen the oscillations and reduce overshooting, which made the ride much smoother. I iterated between $K_p$ and $K_d$ to find the best balance. My final gains are $K_p = \langle Kp\_final \rangle$ and $K_d = \langle Kd\_final \rangle$. These values provided a good balance, letting the car correct errors fast but not become unstable. The tracking performance for these gains is shown in `pid_circle.png`, `pid_left.png`, and `pid_wave.png`, which all show the car following the reference path closely.

<img width="593" height="412" alt="pid_wave" src="https://github.com/user-attachments/assets/6926b1e2-fd30-4f48-9bb0-6fbe6146b542" />
<img width="577" height="368" alt="pid_left" src="https://github.com/user-attachments/assets/14c7571a-cba7-49f3-8282-3cebcc8b16a1" />
<img width="511" height="437" alt="pid_circle" src="https://github.com/user-attachments/assets/234e9360-6766-4ed3-a5ca-710ce7d6f291" />


**3.** To tune the lookahead distance for the Pure Pursuit controller, I tested several values on the wave path in the sandbox map. When the lookahead was too small, the car reacted too aggressively to changes in curvature and produced noticeable oscillations in the real path. When the lookahead was too large, the controller became smoother but failed to follow the wave accurately, especially in the tighter turns. I gradually increased and decreased the lookahead value to balance stability and accuracy. The final lookahead distance I selected was <L_final>, which provided smooth tracking without overshooting and maintained good accuracy. The resulting tracking performance for the final tuned value is shown in pp_wave.png.  
<img width="500" height="400" alt="pp_wave" src="https://github.com/user-attachments/assets/16e36382-84d7-4483-b005-df97c03c5d1b" />

**4.** When I set the lookahead distance to a value that was significantly smaller than the tuned value (<L_small>), the controller behaved too aggressively. The car turned sharply, produced oscillations, and frequently over-corrected while following the wave path. This led to unstable tracking, as shown in pp_small.png. When I set the lookahead to a much larger value (<L_large>), the car aimed too far ahead on the path. This made the motion smooth, but the vehicle cut corners and could not match the tight curvature of the wave. The tracking error increased in curved segments, as shown in pp_large.png. In summary, a small lookahead leads to unstable and oscillatory tracking, while a large lookahead produces smoother but less accurate behavior. The tuned lookahead from Q3 provides the best overall balance.
<img width="500" height="400" alt="pp_large" src="https://github.com/user-attachments/assets/fecbf371-96de-495a-a6de-2a938361f68b" />
<img width="500" height="400" alt="pp_small" src="https://github.com/user-attachments/assets/0d2dc9fd-a64a-4885-b674-06b72cec9ecc" />

**5.** When the circle radius is large, the Pure Pursuit controller tracks the path easily because the curve is gentle. The car follows smoothly with small tracking error. When the radius is very small, the curve becomes sharp, and the controller has difficulty keeping up. The car tends to overshoot or cut the corner, and the tracking error becomes larger.      
<img width="500" height="400" alt="Circle_r0 5" src="https://github.com/user-attachments/assets/b1c50fcf-95e7-4c6b-9588-8d7b5e9bca98" />
<img width="500" height="400" alt="Circle_r5" src="https://github.com/user-attachments/assets/ae71303f-846b-48f5-8793-9433be4a7cde" />

**6.** To tune the MPC parameters, I focused on the balance of planning quality and computation time. I first tuned the horizon $T$. A $T$ that was too short made the controller cannot see far, so it was bad for sharp turns or avoiding obstacles. A $T$ that was too long was too slow to compute. After $T$, I tuned $K$, the number of samples. A low $K$ value made the steering jerky, because it missed the best control. A high $K$ value made the control smooth, but was very slow to compute. I chose $K = \langle K\_final \rangle$ and $T = \langle T\_final \rangle$ because they gave a good balance. The controller can plan far enough and the control is smooth, but it is not too slow. 

[cite_start]The `saw` path is very difficult because it has sharp points[cite: 221]. These points are an instant change in direction. A real car has physical limits (kinematics) and cannot change its direction instantly. The car must follow a smooth curve because it has a turning radius. So, it is physically impossible for the car to follow the sharp points. The controller will always cut the corner and make it a round curve. This gives a high tracking error at the sharp points.

**7.**
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/3e0f893e-4eca-44e1-ae29-a82563b162ae" />


**8.** I would implement a rewarding cost method, such as a negative cost for progress along the path, to encourage faster solutions. Another idea could be boundary proximity, in which it would be penalized for getting too close to the edge of the map. The third term could be adding obstacle prediction to calculate the time or distance needed to avoid a collision.

**9.** We compared the robustness of the three tuned controllers (PID, Pure Pursuit, and MPC) under both low-speed (0.5 m/s) and high-speed (1.5–2.0 m/s) path-tracking conditions.

PID Controller
PID works well on smooth and low-curvature paths. At higher speeds, however, it becomes sensitive to cross-track error changes, leading to overshoot and oscillations. Its performance degrades significantly on tight turns or rapidly changing paths.

Pure Pursuit (PP)
PP is more robust than PID on moderate-curvature paths. Its behavior depends heavily on the lookahead distance: a properly tuned lookahead improves stability, but at high speeds PP still struggles with sharp curves because it does not predict future path curvature. Overall, PP is more stable than PID in fast motion but still limited.

Model Predictive Controller (MPC)
MPC is the most robust among the three. By evaluating multiple future rollouts, it maintains stability even at high speeds and during sharp turns. MPC consistently produced the smallest tracking error and the most stable behavior in high-speed tests.


**10.**  https://github.com/user-attachments/assets/289c6dcd-df5a-4adc-ac74-99e9578cc8b2

**11.** PID: <img width="1920" height="1200" alt="PID_Circle" src="https://github.com/user-attachments/assets/3f184f34-61d5-42f8-b2c3-47421fa47506" />  Video: https://github.com/user-attachments/assets/debc3b07-cf1d-4329-a069-d833d946e753  
        PP:  <img width="1756" height="1464" alt="image" src="https://github.com/user-attachments/assets/2dd29fa6-eaa3-48ef-8bc5-92da743a1b32" /> Video: https://github.com/user-attachments/assets/7634704f-27cb-4ab2-8fe4-ca5b3c06566e  
        MPC: <img width="1920" height="1200" alt="MPC_Circle_final" src="https://github.com/user-attachments/assets/df5e9526-db9d-4dcb-a96f-039e42571123" />  Video: https://github.com/user-attachments/assets/a711ecca-3335-4b0f-b0f5-39913fd7b9cc



