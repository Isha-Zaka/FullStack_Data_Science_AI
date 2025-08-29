# Seaborn - make better and beautiful plots


# there are different types of Plots

# Distribution  --> Distribution plots are plots which allows us to visualize the disctribution of data sets.
# These plots are:
#  -> distplot/histplot
#  -> jointplot
#  -> pairplot
#  -> rugplot

# Categorical  --> 


import seaborn as sns
import matplotlib.pyplot as plt


df = sns.load_dataset('tips')
df


sns.histplot(data=df)
