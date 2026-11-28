


euro=float(input("Введіть суму:"))
full_part=int(euro)
frac_part=round(euro-full_part,2)

cash=[ 500,200,100,50,20,10,5 ]
coins=[2,1,0.5,0.2,0.1,0.05,0.02,0.01]

cash_count=0
for cash in cash:
    k=0
    while full_part>=cash:
        full_part-=cash
        k+=1
    cash_count+=k
    if k!=0:
        print(str(k)+" x "+str(cash))

res=full_part+frac_part
coin_count=0
for coin in coins:
    k=0
    while res>=coin:
        res-=coin
        res=round(res,2)
        k+=1
    coin_count+=k
    if k!=0:
        print(str(k)+" x "+str(coin))

print("Кількість банкнот:"+str(cash_count))
print("Кількість монет:"+str(coin_count))
