bill=5000
people=5
names=["tedi","lili","nati","betty","beki"]
def splitbill(bill, people, tip_rate=0.10):
    tip=bill*tip_rate/100
    totalBill=bill+tip
    forEach=totalBill/people
    return forEach

pay=splitbill(bill, people, tip_rate=0.10)
for person in names:
    print(person, "will get" , pay ,"ETB to pay")
