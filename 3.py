import math
import numpy as np
import matplotlib.pyplot as plt
#Constants
g = 9.8# acceleration due to gravity(m/s^2)
print("Acceleration due to gravity(g):" , g ,"m/s^2")
#Initial conditions
u=10#initial velocity (m/s)
theta=30 #launch angle in degrees
theta_rad=math.radians(theta)# Convert to radians
print("Initial velocity(u):",u,"m/s")
print("Launch angle(theta):",theta ,"degrees")
print("-"*40)
# Range:y=0
R=(u**2)*(math.sin(theta_rad))/g
H=(u**2)*(math.sin(theta_rad)**2)/(2*g)
print("Maximum height(H)",H, "m")
#Time of flight(T)
T= (2*u*math.sin(theta_rad))/g
print("Time of flight(T):",T,"s")
#Horizontal and vertical components of velocity
u_x=u*math.cos(theta_rad)
u_y=u*math.sin(theta_rad)
print("Horizontal components of velocity(u_x):",u_x,"m/s")
print("Vertical component of velocity(u_y):",u_y,"m/s")
#Plotting the trajectory
t_values= np.linspace(0,T,num=50000)
x_values=u*np.cos(theta_rad)*t_values
y_values=u*np.sin(theta_rad)*t_values-0.5*g*t_values**2
plt.plot(x_values,y_values)
plt.title("Projectile motion trajectory")
plt.xlabel("Horizontal Distance(m)")
plt.ylabel("Vertical Distance(m)")
plt.ylim(0,H + 1)
plt.xlim(0,R + 1)
plt.grid()
plt.show()