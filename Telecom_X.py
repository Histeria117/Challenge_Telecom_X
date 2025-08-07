import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import requests as req
import plotly.express as px

url='https://raw.githubusercontent.com/ingridcristh/challenge2-data-science-LATAM/refs/heads/main/TelecomX_Data.json'
res=req.get(url)
data=res.json()
#print(data)
datos=pd.json_normalize(data,sep='_')
datos['Churn']=datos['Churn'].replace({'':'No'})
#print(datos['Churn'].unique())
datos['Churn']=datos['Churn'].replace({'Yes':True,'No':False})
#print(datos.columns)
#print(datos['customer_gender'].unique())
columnas=list(datos.columns)
#print(columnas)
datos_yes_no=['customer_Partner','customer_Dependents','phone_PhoneService','account_PaperlessBilling']
datos_bool=['Churn','customer_SeniorCitizen','customer_Partner','customer_Dependents','phone_PhoneService','account_PaperlessBilling']
for col in datos_yes_no:
    datos[col]=datos[col].replace({'Yes':True,'No':False})

datos['customer_SeniorCitizen']=datos['customer_SeniorCitizen'].replace({1:True,0:False})

#datos['account_Charges_Total']=datos['account_Charges_Total'].astype(np.float64)

for col in datos.columns:
    print(f'La columna {col} contiene los siguientes datos unicos {pd.unique(datos[col])}') #comprobacion de datos unicos

for col in datos_bool:
    datos[col]=datos[col].astype(bool)

sin_val_total=list(datos[datos['account_Charges_Total'] == ' '].index)

datos.loc[sin_val_total,'account_Charges_Total']=datos.loc[sin_val_total,'account_Charges_Total'].apply(lambda x: x.replace(' ','0'))
datos['account_Charges_Total']=datos['account_Charges_Total'].astype(np.float64)
print(datos.info())
for col in datos.columns:
    print(f'La columna {col} contiene los siguientes datos unicos {pd.unique(datos[col])}') #comprobacion de datos unicos

for col in datos.columns:
    print(datos[datos[col]==' '].index) #comprobacion de los datos vacios en las columnas

datos['Cuentas_Diarias']=round(datos['account_Charges_Monthly']/30,2);
print(datos.head(5))


info_cuentas_diarias={'Desviacion estandar':float(round(datos['Cuentas_Diarias'].std(),2)),'Media':float(round(datos['Cuentas_Diarias'].mean(),2)),'Mediana':float(round(datos['Cuentas_Diarias'].median(),2))}
info_cuentas_Mensuales={'Desviacion estandar':float(round(datos['account_Charges_Monthly'].std(),2)),'Media':float(round(datos['account_Charges_Monthly'].mean(),2)),'Mediana':float(round(datos['account_Charges_Monthly'].median(),2))}
info_cuentas_Totales={'Desviacion estandar':float(round(datos['account_Charges_Total'].std(),2)),'Media':float(round(datos['account_Charges_Total'].mean(),2)),'Mediana':float(round(datos['account_Charges_Total'].median(),2))}

fig=px.histogram(datos, x = 'customer_gender', color = 'Churn', barmode = 'group',title='Proporcion de clientes dados de baja y existentes',
                 color_discrete_sequence=['purple','black'])
fig.update_layout(xaxis_title='Genero',yaxis_title='Usuarios (Churn)')
fig2=px.histogram(datos,x='account_Contract',barmode='group',color='Churn',title='Proporcion de clientes por tipo de contrato',color_discrete_sequence=['green','pink'])
fig3=px.histogram(datos,x='account_PaymentMethod',barmode='group',color='Churn',title='Proporcion de clientes por tipo de metodo de pago')
fig4=px.histogram(datos,x='account_Charges_Total',barmode='group',color='Churn',title='Proporcion gasto total por cliente')
fig.show()
fig2.show()
fig3.show()
import seaborn as sns
import matplotlib.pyplot as plt

sns.boxplot(x='Churn', y='account_Charges_Total', data=datos)
plt.title('Distribución del Total Gastado según Churn')
plt.show()


#Introducción:El siguiente analisis se realizo con el objetivo de identificar las posibles bajas de clientes en el sistema siendo importante usar los datos que
# proporciona el dataset.
#Se trataron varios datos inncluyendo algunos los cuales se cambiaron de tipo de dato para facilitar su uso en un futuro ademas se cambio el tipo de dato de
#los datos que tenian valor si y no a datos booleanos, se trataron valores nulos asi como tambien se aseguro de que ningun dato tuviera duplicados
#Con la figura 1 podemos concluir que usuarios del genero femenino son los que mas dejaron la empresa, en la figura 2 los usuarios que mas dejaron la empresa son aquellos con un contraro mensual
# y los que menos son los que tienen un contrato de 2 años, el metodo de pago preferido en la figura 3 muestra ser el cajero electronico sinembargo es tambien el metodo que mas clientes se fueron de la empresa
# Los clientes que gastan más tienden a quedarse, lo que podría indicar mayor satisfacción o dependencia del servicio.
# Los que hacen churn podrían ser usuarios de bajo consumo o con menor compromiso financiero
