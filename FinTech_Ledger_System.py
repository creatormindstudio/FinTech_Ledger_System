class InvalidAmountError(Exception):
    pass
class TypingError(Exception):
    pass 
class System:
    def __init__(self,wallet_blnc,item_price, quantity):
        self.wallet_blnc=wallet_blnc
        self.item_price=item_price
        self.quantity=quantity      
class Detail(System ):    
   def __init__(self,wallet_blnc,item_price, quantity, deposit='no',d_here=0):
        
            super().__init__(wallet_blnc,item_price, quantity)      
            self.deposit=deposit 
            self.d_here=d_here
            self.deposit = 'no'
        
   def Processor (self): 
        try:
            #super ().__init__(self)                    
            gross_total  =  self.item_price  * self.quantity 
            if self.item_price<=0:
                raise InvalidAmountError 
            if self.quantity<=0:
                raise InvalidAmountError     
            if self.quantity>=10:
                discount =gross_total*(20/100)
            elif self.quantity>=5:
                discount=gross_total*(10/100)
            else :
                discount=0    
            final_bill=gross_total-discount
            if self.wallet_blnc>= final_bill:
               self.wallet_blnc-=final_bill
               print(f'--------SUCCESS------new balance→{self.wallet_blnc}-------')
            else :
               r_amt=final_bill-self.wallet_blnc
               print (f'INSUFFICIENT FUND \n You have to pay →{r_amt}')
               self.deposit =input('Do You Want Deposit?: ')                      
            while self.deposit.lower( ) =='yes' and self.wallet_blnc<final_bill:
                    self.d_here=float(input( 'DEPOSIT HERE→ '))
                    
                    if self.d_here>=0:
                        self.wallet_blnc+=self.d_here
                        still_needed = final_bill   - self.wallet_blnc   
                    else:
                        raise InvalidAmountError      
                    if self.wallet_blnc>=final_bill:
                        self.wallet_blnc-=final_bill
                        print(f'--------SUCCESS------new balance→{self.wallet_blnc}-------')
                        break
                    else:
                            still_needed = final_bill - self.wallet_blnc
        
                            print(f' You still have to pay →{still_needed}') 
                            self.deposit=input('Do You Want Deposit More?:')    
                            if self.wallet_blnc < final_bill and self.deposit.lower( )!='yes':
                                print('TRANSACTION CANCELLED! ' )
                             
        except (TypingError, ValueError)as e:
                                print ('Somethinge went wrong \n perhaps there is any typing mistake')
        except  InvalidAmountError as i:
                                print('Somethinge went wrong \n perhaps you entered invalid amount like negative amount')                                                    
wallet_blnc=2000   
while True :
    print(f'-----WALLET BALANCE→{wallet_blnc}-----')  
    try:
          
            item_price=float(input('Enter item price→'))
        
            quantity = int(input('Enter quantity of item→'))
            a=Detail(wallet_blnc,item_price, quantity, 'no',0)
            a.Processor()   
            wallet_blnc=a.wallet_blnc 
    except ValueError as x:
        print ('somethinge went wrong')           
    m_clc=input ('\nDo you want to calculate more?:')
    print ('\n')
    if m_clc.lower( )!= 'yes':
        break
        
  
              
        
