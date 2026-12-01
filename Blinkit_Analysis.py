#import libraries

import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

#load data
df=pd.read_csv("D:\\Excel&CSV\\blinkit_data.csv")
print(df)

#exploring the data
print(df.head())
print(df.head(19))
print(df.tail (3))

#size of Data
print("Size of data= ",df.shape)

#imformation of field
print(df.columns)

#datatype of field
print(df.dtypes)

#structure of data
print(df.info())

#Data Cleaning

print(df['Item Fat Content'].unique())

df['Item Fat Content']=df['Item Fat Content'].replace({'LF':'Low Fat',
                                                      'low fat':'Low Fat',
                                                      'reg':'Regular'}
                                                      )
print(df['Item Fat Content'].unique())

#BUSINESS  REQUIREMENT****************
    #KPI's Requirements
#Total Sales
TotalSales=df['Sales'].sum()
print(f"Total Of Sales= {TotalSales}")

#Average  Sales
AverageSales=df['Sales'].mean()
print(f"Average Of Sales= {AverageSales}")

#Number of Items
no_of_items_sold=df['Sales'].count()
print(f"no_of_items_sold= {no_of_items_sold}")

#Average Rating
AverageRating=df['Rating'].mean()
print(f"Average Of Rating= {AverageRating}")


#CHART'S REQUIREMENTS*******************
    #Total Sales by fat
Sales_by_fat=df.groupby('Item Fat Content')['Sales'].sum()
plt.pie(Sales_by_fat,labels=Sales_by_fat.index,
                     autopct='%.1f%%',
                     startangle=90)
plt.title("Sales by Fat Content")
#plt.axis('equal')
plt.show()

    #Total Sales by items type
Sales_by_Item_Type=df.groupby('Item Type')['Sales'].sum()
Sales_by_Item_Type.plot(kind='barh')
plt.xlabel("Total Sales")
plt.ylabel("Items Type")
plt.title("Total Sales By Item Types")
plt.show()

    #Fat content by oulet for total sales
fat_contentByOutlet_for_TotalSales=df.groupby(['Outlet Location Type','Item Fat Content'])['Sales'].sum().unstack()
fat_contentByOutlet_for_TotalSales.plot(kind="bar")
plt.xlabel("outlet location tier")
plt.ylabel("total sales")
plt.legend(title="Item Fat Content")
plt.title("Outlet Tier by item fat content")
plt.show()


    #Total sales by outlet establishment
Sales_by_Item_Type=df.groupby('Outlet Establishment Year')['Sales'].sum()
Sales_by_Item_Type.plot(kind='line',linestyle='-',marker='*')
plt.xlabel("Outlet Establishment Year")
plt.ylabel("Total Sales")
plt.title("Total Sales By Outlet Establishment")
plt.show()

    #Sales by Outlet size
sales_by_outletSizet=df.groupby('Outlet Size')['Sales'].sum()
plt.pie(sales_by_outletSizet,labels=sales_by_outletSizet.index,
                     autopct='%.1f%%',
                     startangle=90)
plt.title("Sales by Outlet size")
plt.axis('equal')
plt.show()

    #Sales by Outlet Location
Sales_by_Outlet_Location=df.groupby('Outlet Location Type')['Sales'].sum()
Sales_by_Outlet_Location.plot(kind='bar',color='red')
plt.xlabel('Outlet Location Type')
plt.ylabel('Total Sales')
plt.title('Sales by Outlet Location')
plt.show()