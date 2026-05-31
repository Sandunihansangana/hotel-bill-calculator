roomchargeperday=float(input('Enter room charge:'))
numberofdays=int(input('Enter no of days:'))
foodcharges=float(input('Enter food charge:'))
servicechargepercentage=int(input('Enter service charge percentage:'))
subtot=(roomchargeperday*numberofdays)+foodcharges
servicecharge=subtot*15/100
finalbil=subtot+servicecharge
print('subtot:',subtot)
print('servicecharge:',servicecharge)
print('finalbil:',finalbil)
