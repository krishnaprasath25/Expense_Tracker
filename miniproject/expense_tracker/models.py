from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):

    Category_Type_choice=[
        ('Income','Income'),
        ('Expense','Expense')
    ]
    
    
    category_name=models.CharField(max_length=150)
    category_type=models.CharField(max_length=156,choices=Category_Type_choice)
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='categories')
    
    
    def __str__(self):
        return f'{self.user} {self.category_type.title()} {self.category_name}'

class ExpenseList(models.Model):
    transaction_types=[
        ('Expense','Expense'),
        ('Income','Income')
    ]    
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='expenses')
    type=models.CharField(max_length=10,choices=transaction_types)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='expenses')
    description=models.TextField(blank=True,null=True)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)   

    date=models.DateField()


    def __str__(self):
        return f'{self.user}-{self.type}-{self.category}-{self.amount}' 
