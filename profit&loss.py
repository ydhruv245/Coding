
def profit(CP,SP):
    if SP>CP:
        profit=(SP-CP)*100/CP
        print("Profit",profit)
        
    elif SP<CP:
        loss=(SP-CP)*100/CP
        print("Loss",loss)
    else:
        print("no profit, no loss") 
SP=int(input("Enter a SP: "))
CP=int(input("Enter a CP: ")) 
profit(CP,SP)
def profit(mp,a,cp):
    if(mp-mp*a/100)>cp:
        profit=((mp-mp*a/100)-cp)*100/cp
        print("Profit",profit)
        
    elif (mp-mp*a/100)<cp:
        loss=((mp-mp*a/100)-cp)*100/cp
        print("Loss",loss)
    else:
        print("no profit, no loss") 
mp=int(input("Enter a MP: "))
a=int(input("Enter a A: ")) 
cp=int(input("Enter a CP: ")) 
profit(mp,a,cp)




