

import time
import os
import sys
import sqlite3
conn=sqlite3.connect("user_data.db")
cur=conn.cursor()
usern,userp,userid="","",0
def log_in():
    global usern,userp,userid
    bos=input("owner or coustomer or wanna exit (o/c/e) : ")
    if "o" in bos:

        cheak = input("you already have an account ? (y/n) : ")
        if "y" in cheak.lower():
            aluser = input("enter the user name : ")
            alpass = input("enter the pass word : ")
            try:
                cur.execute("""SELECT user_id,name,password FROM user_data""")
                rows= cur.fetchall()
                found = False

                for row in rows:
                        userid,usern, userp= row
                        
                        if aluser == usern and alpass == userp:
                            found = True
                            print("Login successful!")
                            return True
                            break
                if not found:
                    print("Invalid username or password")
                    return False
                    
                else:
                    print("Invalid username or password")
            
            
            except Exception as e:
                print(e)
                print("Invalid username or password")
        elif "n" in cheak.lower():
            newuser = str(input("enter the user name : ")).lower()
            newpass = str(input("enter the pass word : ")).lower()
            cur.execute('''CREATE TABLE IF NOT EXISTS user_data (
                        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name VARCHAR(100) NOT NULL,
                        password VARCHAR(100),
                        account INT
                        
                        );''')
            cur.execute("""INSERT INTO user_data(name,password,account) VALUES (?,?,?);""",(newuser,newpass,0))
            conn.commit()

            cur.execute('''CREATE TABLE IF NOT EXISTS user_books (
                        
                        user_id INT NOT NULL ,
                        book TEXT,
                        bookrate INT,
                        piece INT,
                        FOREIGN KEY (user_id) REFERENCES user_data(user_id)
                        
                        );''')
            cur.execute("""SELECT user_id FROM user_data WHERE name=? AND password=?;""",(newuser,newpass))
            userid=cur.fetchone()[0]
            # userid = cur.lastrowid
            usern,userp=newuser,newpass
            cur.execute("""INSERT INTO user_books(user_id,book,bookrate,piece) VALUES (?,?,?,?);""",(userid,"hacker",500,1))
            conn.commit()
            cur.execute("""INSERT INTO user_books(user_id,book,bookrate,piece) VALUES (?,?,?,?);""",(userid,"py",500,1))
            conn.commit()
    


        
        
            return True
        else:
            print("Invalid input")
            return False

    elif "c" in bos:
        
        try:
            print("these are the bookshop owner's name \n whose shop youre intrested to buy books")
            cur.execute("""SELECT user_id,name FROM user_data""")     
            for row in cur.fetchall():
                print(f"{row[0]} for {row[1]}")
            inp=input()
            cur.execute("""SELECT name FROM user_data WHERE user_id=?""",(inp,))     
            ownwername=cur.fetchone()[0]
            

            cur.execute("""SELECT account FROM user_data WHERE user_id=?""",(inp,))
            rup=cur.fetchone()[0]
            os.system('cls' if os.name == 'nt' else 'clear')
            print()
            print(f"{ownwername} have : ")
            cur.execute("""SELECT book,bookrate,piece FROM user_books WHERE user_id=?""",(inp,))
            books=[row for row in cur.fetchall()]
            z=1
            for i,j,pi in books:
                print(z,"for",i,"\t",j,"rupees",f"({pi} piece(s) left)")

                z+=1
            print()
            inn=int(input())
            bookname,rate,pi=books[inn-1]
            
            if pi>0:

                print(f"you have selected {bookname} book which costs about {rate}rupees\n are you sure ,you wanna buy this ")
                usersaid=input("y/n: ")
                if "y" in usersaid:
                    rup+=rate
                    cur.execute("""UPDATE user_data SET account=? WHERE user_id=? """,(rup,inp))
                    conn.commit()
                    pi-=1
                    cur.execute("""UPDATE user_books SET piece=? WHERE user_id=? AND book=? """,(pi,inp,bookname))
                    conn.commit()
                    print("successfully purchased")
                elif "n" in usersaid:
                    print("okay! take a look at other books")

                else:
                    print("invalid input")
            else:
                print(f"{bookname} book is currently not available")
                print("try other books")

        except Exception as e:
            print(e)
            print("there is no bookshop yet")


    elif "e" in bos:
        return False
   
        


class library:
      
    def __init__(self):
        pass

    def dots(self):
        for i in range(5):
            time.sleep(1)
            print(".", end=" ", flush=True)

    def show(self):
        print()
        print("loading", end=" ")
        self.dots()
        time.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')
        print()
        print("we have : ")
        cur.execute("""SELECT book,bookrate,piece FROM user_books WHERE user_id = ?""",(userid,))
        books=[row for row in cur.fetchall()]
        for i,j,p in books:
            print(i,"\t",j,"rupees",f"({p} piece(s) left)")
        print()

    def add(self):
        print()
        print("loading", end=" ")
        self.dots()
        time.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')
        print()
        a = input("book name : ")
        b=input("book rate: ")
        p=int(input("how many piece(s): "))
        cur.execute("""INSERT INTO  user_books(user_id,book,bookrate,piece) VALUES(?,?,?,?)""",(userid,a,b,p))
        conn.commit()
        print()
        print("loading..")
        time.sleep(0.5)
        os.system("cls" if os.name == 'nt' else 'clear')
        print("added")
        print()

    def removee(self):
        print()
        print("loading", end=" ")
        self.dots()
        time.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')
        try:
            q = input("Name of the book you want to remove : ")
            cur.execute("""DELETE FROM user_books WHERE user_id = ? AND book =?""",(userid,q))
            conn.commit()
            print("removed")
            print()
        except ValueError:
            print()
            print("book not found")
            print()

    def account(self):
        print("loading",end="")
        self.dots()
        time.sleep(1)

        os.system('cls' if os.name == 'nt' else 'clear')
        cur.execute("""SELECT account FROM user_data WHERE user_id=?""",(userid,))
        rup=cur.fetchone()[0] 
        print(f"account balance:{rup}")


def main():
    try:
        cur.execute("""SELECT user_id,book FROM user_books WHERE piece<=0 """)
        de=[r for r in cur.fetchall()]
        for i in de:
            id,book=i
            cur.execute("""DELETE FROM user_books WHERE user_id=? AND book=?""",(id,book))
            conn.commit()
    except Exception:
        pass
    while True:
        if log_in():
            lalit = library()
            while True:
                try:
                    ab = int(input("1 for show books\n2 for add books\n3 for remove book\n4 for account details\n5 for exit : "))
                    if ab == 1:
                        lalit.show()
                    elif ab == 2:
                        lalit.add()
                    elif ab == 3:
                        lalit.removee()
                    elif ab == 4:
                        lalit.account()
                    elif ab == 5:
                        
                        break
                    else:
                        print()
                        print("invalid option try again")
                        print()
                except Exception as e:
                    print(e)
                    print("invalid option try again")
                    print()

            print("thanks for visiting ")
            print("__________________________________")
        else:
            print("thank you")
            break
main()

conn.close()
