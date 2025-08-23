

import matplotlib.pyplot as plt

x = [1,2,3,4,]
y=[15,30,25,26]

plt.plot(x,y)
plt.show()



months = [1,2,3,4,]
sales=[1000,1500,1200 ,1800]

plt.plot(months,sales, color="green", linestyle="--", linewidth="2", marker="o", label="Sales Data")

plt.show()



months = [1,2,3,4,]
sales=[1000,1500,1200 ,1800]

plt.plot(months,sales, color="green", linestyle="--", linewidth="2", marker="o", label="Sales Data 2025")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.title("Sales Data")
plt.legend()


plt.show()



months = [1,2,3,4,]
sales=[1000,1500,1200 ,1800]

plt.plot(months,sales, color="green", linestyle="--", linewidth="2", marker="o", label="Sales Data 2025")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.title("Sales Data")
plt.legend()
plt.grid(color="purple" , linestyle=":" , linewidth="1")
plt.xticks([1,2,3,4], ['M1', 'M2', 'M3' , 'M4'])
#plt.yticks([1000,1500,1200 ,1800])
plt.show()





months = [1,2,3,4,]
sales=[1000,1500,1200 ,1800]


plt.bar(months, sales, color="green", label="Sales Data 2025")

plt.xlabel("Months")
plt.ylabel("Sales")
plt.title("Sales Data")
plt.legend()




months = [1,2,3,4,]
sales=[1000,1500,1200 ,1800]


plt.bar(months, sales, color="green", label="Sales Data 2025")
plt.grid(color='gray')
plt.xlabel("Months")
plt.ylabel("Sales")
plt.title("Sales Data")
plt.legend()

