#python code 
import pandas as pd
df=pd.read_csv("sales_2023_H1.csv")
ds=pd.read_csv("sales_2023_H2.csv")
l=list(df.columns)
df.columns=df.columns.str.strip().str.lower()
ds.columns=ds.columns.str.strip().str.lower()
ds.columns=df.columns                       
result=pd.concat([df,ds],axis=0,ignore_index=True)     
result.drop_duplicates(inplace=True)
inval=result[result["quantity"].isna() | (result["quantity"]<=0)]  
result=result[result["quantity"]>0]                                 
result=result.dropna(subset=["quantity"])
result["discount_pct"]=result["discount_pct"].clip(lower=0).fillna(0).clip(upper=90)
result["region"]=result["region"].str.strip().str.upper()           
x=pd.read_csv("products.csv")
x.drop_duplicates(subset="product_id",inplace=True)
y=pd.read_csv("customers.csv")
y.drop_duplicates(subset="customer_id",inplace=True)
y["region"]=y["region"].str.strip().str.upper()                    
price_map=x.set_index("product_id")["list_price"]
result["unit_price"]=result["unit_price"].fillna(result["product_id"].map(price_map))
inval=pd.concat([inval, result[result["unit_price"].isna()]])       
result=result.dropna(subset=["unit_price"])                         
region_map=y.set_index("customer_id")["region"]
result["region"]=result["region"].fillna(result["customer_id"].map(region_map))
result["region"]=result["region"].fillna("UNKNOWN")                
d=result["order_date"].str.strip()                                  
dt=pd.to_datetime(d,format="%Y-%m-%d",errors="coerce")
dt=dt.fillna(pd.to_datetime(d,format="%d/%m/%Y",errors="coerce"))
dt=dt.fillna(pd.to_datetime(d,format="%b %d, %Y",errors="coerce"))
assert dt.notna().all(), "some dates did not match any format"
result["order_date"]=dt.dt.strftime("%d-%m-%Y")
result["quantity"]=result["quantity"].astype(int)
result["sales"]=result["quantity"]*result["unit_price"]*(1-result["discount_pct"]/100)
u=result["sales"].mean()
s=result["sales"].std()
result["month"]=result["order_date"].str[3:5].astype(int)
z = (result["sales"] - u) / s
zq=(result["quantity"]-result["quantity"].mean())/result["quantity"].std()          
g=result.groupby("product_id")["unit_price"]
zp=(result["unit_price"]-g.transform("mean"))/g.transform("std")                    
out=(z.abs()>3)|(zq.abs()>3)|(zp.abs()>3)
n=result[out]
result=result[~out]
inval=pd.concat([inval, n])
inval.to_csv("invalid_data.csv",index=False)
l=df.columns.tolist()
for c in l:
    if c not in result.columns:
        result[c]=df[c]
result.to_csv("final_data.csv",index=False)
