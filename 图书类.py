class Book():
   def __init__(self,title,author,publisher,price,isbn,category):
       self.title = title
       self.author = author
       self.publisher = publisher
       self.price = price
       self.isbn = isbn
       self.category = category
   def __str__(self):
       return f'书名: {self.title},作者： {self.author},出版社： {self.publisher},价格：{self.price},编号： {self.isbn},分类： {self.category}'



