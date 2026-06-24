from 图书类 import Book
class Bookcms:
    book_list=[]#存放书名
    def view(self):
        print('  图书管理系统  ')
        print('-'*34)
        print('1.增添一本图书')
        print('2.删除一本图书')
        print('3.修改图书信息')
        print('4.查询所有图书信息')
        print('5.查询一本图书信息')
        print('6.保存图书信息')
        print('7.加载学生信息')
        print('0.退出')
        print('-'*34)

    def add_book(self):
        title=input('请输入你想阅读的书籍： ')
        author=input('请输入这本书作者的名字： ')
        pubulisher=input('请输入这本书的出版社:')
        price=int(input('请输入这本书的价格:'))
        isbn=input('请输入这本书的编号: ')
        category=input('请输入这本书的类别: ')
        book=Book(title,author,pubulisher,price,isbn,category)
        self.book_list.append(book)
        print('添加成功')
    def delete_book(self):
        select_book = input('请问你要删除那个本书： ')
        found=False
        if len(self.book_list) == 0 :
            print('该系统没有储存图书数据')
        for target in self.book_list:
            if target.title == select_book:
                found=True
                self.book_list.remove(target)
                print('删除成功')
                break
        if not found:
            print('没有找到此书')


    def update_book(self):
        found_book=input('请问你要更改哪本书的信息')
        found=False#假设这本书没有找到
        if len(self.book_list) == 0 :
            print('该系统还为储存图书')
        for book in self.book_list:
            if book.title == found_book:
                found =  True#这本书找到了
                book.price=int(input('请问你要把价格改成什么：'))
                book.isbn=input('请问你要把书的编号改成什么:')
                book.category=input('请问你要把书的分类改成什么:')
                print('修改成功')
                break
        if not found:
            print('没有这本图书')




    def search_one_book(self):
        select_book=input('请输入你要查询哪一本书： ')
        found=False#假设这本书没有找到
        for book in self.book_list:
            if book.title == select_book:
                found=True#成功找到这本书
                print(book)
                break
        if not found:#如果找到了，nottrue所以不执行这一个if.反之，执行。
            print('没有查询到这本书')


    def search_all_book(self):
        if len(self.book_list) == 0:
            print('该系统还未储存图书')
        for novel in self.book_list:
           print(novel)


    def save_book(self):
       data=[book.__dict__ for book in self.book_list]#遍历列表，把列表里的对象全部变成字典键值对形式，以达到能保存成文件的目的
       with open('book_data.txt','w',encoding='UTF-8')as pd:
           pd.write(str(data))


    def load_book(self):
        with open('book_data.txt','r',encoding="UTF-8")as pd:
           data= pd.read()#读出来的文件是字符串，里面是字典列表，我用data作为槽位存放这个读出来的数据
           dict_list=eval(data)#把字符串去掉变为字典列表
           self.book_list=[Book(**dict)for dict in dict_list]#先循环字典列表，把每一个字典提取出来匹配成对象，然后存在我的列表里
           for book in self.book_list:#遍历列表每一个对象，输出
               print(book)

    def start(self):
        while True:
            self.view()
            switch=input('请输入你是否需要进入图书管理系统（Y/N）->  ')#可以随意改变的变量,电脑向用户提问题,用户回答问题
            if switch.lower() == 'n':
                print('好的，图书管理系统已经退出')
                break
            choice = input('请输入你要进行的操作: ')
            if choice == '1':
                print('请添加你的图书')
                self.add_book()
            if choice == '2':
                print('请删除你要删除的书')
                self.delete_book()
            if choice == '3':
                print('请修改图书信息')
                self.update_book()
            if choice == '5':
                print('查询一本图书信息')
                self.search_one_book()

            if choice == '4':
                print('查询所有图书信息')
                self.search_all_book()
            if choice == '6':
                self.save_book()
                print('保存成功')
            if choice == '7':
                self.load_book()
                print('加载学生信息成功')

            if choice == '0':
                really=input('你真的要退出吗？（Y/N）  ')
                if  really.lower() =='y':
                    self.save_book()
                    print('管理系统已经退出')
                    break



