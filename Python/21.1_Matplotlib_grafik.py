import matplotlib.pyplot as plt
import numpy as np

"""

x = [1,2,3,4,5,6,7,8]
y = [1,4,9,16,25,36,49,64]
plt.plot(x,y,color = 'red',linewidth ='5')           # grafik oluşturuyo
plt.axis([0,6,0,36])
plt.title("Grafik")
plt.xlabel('xlabel')
plt.ylabel('ylabel')

"""
"""
x = np.linspace(0,2,100)
plt.plot(x,x,label = 'linear')
plt.plot(x,x**2,label = 'quadratic')
plt.plot(x,x**3,label = 'cubic')

plt.xlabel('xlabel')
plt.ylabel('ylabel')
plt.title('Grafik')

"""
"""
x = np.linspace(0,2,100)

fig,axs = plt.subplots(3)
axs[0].plot(x,x,color='red')
axs[0].set_title('Linear')

axs[1].plot(x,x**2,color='green')
axs[1].set_title('quadratic')

axs[2].plot(x,x**3,color='yellow')
axs[2].set_title('cubic')

plt.tight_layout()
"""


x = np.linspace(0,2,100)
fig,axs = plt.subplots(2,2)
fig.suptitle("grafik")


axs[0,0].plot(x,x,color='red')
axs[0,1].plot(x,x**2,color='green')
axs[1,0].plot(x,x**3,color='yellow')
axs[1,1].plot(x,x**4,color='blue')







plt.show()            # Grafiği gösteriyo


