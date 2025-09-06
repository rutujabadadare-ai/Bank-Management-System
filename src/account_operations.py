from db_config import connect


def create_account():
    name=input("enter your name")
    email=input("enter your E-mail")
    balance=input("Enter your opening balance")
    db=connect() # call this to connect it with database
    cursor=db.cursor() # it allows us to perform CRUD operations on database
    sql="insert into accounts (name,email,balance) values (%s,%s,%s)"
    values=(name,email,balance)
    cursor.execute(sql,values)
    db.commit()
    print("Account Created Successfully!")
    db.close()

def view_account():
    db=connect()
    cursor=db.cursor()
    cursor.execute("select * from accounts")
    accounts=cursor.fetchall()
    print('All Accounts')
    for acc in accounts:# fetch one by one records from variable accounts
        print(f"ID:{acc[0]}, Name:{acc[1]}, Email:{acc[2]}, Balance:{acc[3]},")
    db.close()

def deposit_money():
    acc_id=int(input("Enter account ID"))
    amount=float(input("Enter deposit amount"))
    db=connect()
    cursor=db.cursor()
    cursor.execute("update accounts set balance=balance+%s where id=%s",(amount,acc_id))
    db.commit()
    print("Money Deposited!")
    db.close()

def withdraw_money():
        acc_id=int(input("Enter account ID"))
        amount=float(input("Enter Withdraw amount"))
        db=connect()
        cursor=db.cursor()
        
        # conditions to handle if user enter to withdraw amount greater than available balance

        cursor.execute("select balance from accounts where id=%s",(acc_id,))
        result=cursor.fetchone() #it stores first record of balance
        if result and result[0]>=amount:
                 cursor.execute("update accounts set balance=balance-%s where id=%s",(amount,acc_id))
                 db.commit()
                 print("Money withdrawl successefully!")
                 db.close()
        else:
              print("Insufficient Balance")

        db.close()

def check_balance():
       acc_id=int(input("Enter account ID"))
       db=connect()
       cursor=db.cursor()
       cursor.execute("select name,balance from accounts where id=%s",(acc_id,))
       result=cursor.fetchone() #get balance of user entered id 
       if result:
             print(f"Addount Holder:{result[0]}, Balance:{result[1]}")
       else:
             print("Account not found")
       db.close()
      






