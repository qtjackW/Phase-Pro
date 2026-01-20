import csv
import json
import sqlite3
import time
from time import strftime
from typing import Any

'''
数据图详细
timeBll
id | time | class | money

id 系统编号
time 支付时间
class 支付类型
money 相应金额(恒大于0)

inBll
id | time | class |money
id 系统编号
time 时间
class 详细类型
money 相应金额

outBill
id | time | class | money
id 系统编号
time 时间
class 详细类型
money 相应金额

'''

class Bill:
    def __init__(self):
        self.conn = sqlite3.connect('Bill.db')#打开数据库
        self.cursor = self.conn.cursor()

        #创建数据库
        self.cursor.execute('''
            create table if not exists timeBill
            (
                id integer primary key AUTOINCREMENT,
                time text not null ,
                class text not null,
                class2 text,
                money float not null
            )    
        ''')
        self.conn.commit()

    #增删改查
    def addBill(self, time:str, money:float,class1:str,class2:str):
        if class1 =="支出" or class1 =="收入":
            self.cursor.execute('''
                insert into timeBill(time,class,class2,money) values (?,?,?,?)
            ''',(time,class1,class2,money))
            self.conn.commit()

    def delBill(self, id:int):
        self.cursor.execute('''
        delete from timeBill where id = ?''',(id,))
        self.conn.commit()

    def updateBill(self,id:int,time:str, money:float,class1:str,class2:str):
        self.cursor.execute('''
        update timeBill
        set time = ?,money = ?,class = ?,class2 = ? 
        where id = ?''',(time,money,class1,class2,id))
        self.conn.commit()

    #查看 id all in out allLine
    def look_id(self,id:int):
        self.cursor.execute('''
        select * from timeBill where id = ?''',(id,))
        re = self.cursor.fetchall()
        if not re:
            return
        re = re[0]
        print("----------")
        print(f"时间:{re[1]}")
        print(f"{re[2]}:{re[4]}")
        print(f"备注:{re[3]}")
        print("----------")
        return re
    def look_all(self):
        self.cursor.execute('''
        select * from timeBill order by time''')
        re = self.cursor.fetchall()
        return re
    def look_out(self):
        self.cursor.execute('''
        select * from timeBill where class="支出"''')
        re = self.cursor.fetchall()
        return re
    def look_in(self):
        self.cursor.execute('''
        select * from timeBill where class="收入"''')
        re = self.cursor.fetchall()
        return re
    def print_look(self,re :list[tuple[int,str,float,str]]):
        if not re:
            return
        count = 0
        for data in re:
            print(f"{data[0]} 时间:{data[1]} {data[2]}:{data[3]} 备注:{data[4]}")

            if data[2]=="支出":
                count -= data[4]
            else:
                count +=data[4]
        print(f"总共{data[2]}:{count}")
        print("-"*50)


    def month(self,time :str):
        self.cursor.execute('''select strftime('%Y-%m',time),SUM(money),class from timeBill where class ="支出"''')
        re1 = self.cursor.fetchall()
        self.cursor.execute('''select strftime('%Y-%m',time),SUM(money),class from timeBill where class ="收入"''')
        re2 = self.cursor.fetchall()
        re : tuple[tuple[Any]]
        if not re1 and not re2:
            return None
        elif not re2:
            re = (re1[0],)
        else:
            re = (re1[0], re2[0])
        for data in re:
            if data[0][-1] == time:
                print("*" * 50)
                print(f"{data[0]}:")
                print(f"{data[2]}:{data[1]}")
        print("*" * 50)

    def out_csv(self):
        self.cursor.execute('''select * from timeBill''')
        re = self.cursor.fetchall()
        with open("timeBill.csv", 'w', newline="" , encoding='utf-8') as f:
            cs = csv.writer(f)
            cs.writerow(["编号","时间","类型",'备注','金额'])
            for data in re:
                print(data)
                cs.writerow(data)

    def find_class2(self,class2:str):
        self.cursor.execute('''select * from timeBill where class2 like ?''', (class2,))
        re = self.cursor.fetchall()
        print(re)

    def read_csv(self,path :str):
        with open(path, 'r', encoding='utf-8') as f:
            cs=csv.reader(f)
            next(cs)
            for d in cs:
                id,time,class1,class2,money_str = d[:5]
                money = float(money_str)
                print(money)
                self.cursor.execute('''
                insert into timeBill(time,class,class2,money)values(?,?,?,?)''',(time,class1,class2,money))
            self.conn.commit()

if __name__ == '__main__':
    b = Bill()
    tstr = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

    #b.addBill(tstr,35.23,"支出","测试1")
    #b.addBill(tstr,458,"收入","测试2")

    #b.delBill(1)

    #b.updateBill(3,"0620260121",789,"bug","update")
    """
    b.look_id(1)
    b.print_look(b.look_all())
    b.print_look(b.look_in())
    b.print_look(b.look_out())"""

    #b.read_csv("timeBill.csv")
    #b.print_look(b.look_all())
    b.print_look(b.look_in())