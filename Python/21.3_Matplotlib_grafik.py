import matplotlib.pyplot as plt
import numpy as np

yil = [2011,2012,2013,2014,2015]

oyuncu1 = [8,10,12,7,9]
oyuncu2 = [14,15,27,30,28]
oyuncu3 = [8,5,3,1,4]

"""
# stack plot
plt.plot([],[],color= 'y',label = 'oyuncu1')
plt.plot([],[],color= 'g',label = 'oyuncu2')
plt.plot([],[],color= 'b',label = 'oyuncu3')


plt.stackplot(yil,oyuncu1,oyuncu2,oyuncu3,colors=['y','r','b'])
plt.title('Yıllanra Göre Atılan Goller')
plt.xlabel('yil')
plt.ylabel('Gol')
plt.legend()
plt.show()

"""

# pie grafiği
"""

goal_types = 'Penaltı','Kaleye Atılan Sut','Serbest Vuruş'
goals = [12,35,7]
colors = ['y','r','b']

plt.pie(goals,labels=goal_types,colors=colors,shadow=True,explode=(0.05,0.05,0.05),autopct='%1.1f%%')
plt.show()

"""

"""
plt.bar([0.25,1.25,2.25,3.25,4.25],[50,40,70,80,20],label='BMW',width=.5)
plt.bar([0.75,1.75,2.75,3.75,4.75],[80,20,20,50,60],label='Audi',width=.5)

plt.legend()
plt.xlabel('Gün')
plt.ylabel('Mesafe (km)')
plt.title('Araç Bilgileri')

plt.show()

"""




yaslar = np.random.randint(5,100,25)
yas_gurupları = [0,10,20,30,40,50,60,70,80,90,100]

plt.hist(yaslar,yas_gurupları,histtype='bar',rwidth=0.8)
plt.xlabel('yaş Gurupları')    
plt.ylabel('Kişi sayısı')    
plt.title('Histogram')

plt.show()
