from rest_framework import serializers
from .models import Category,ExpenseList,User

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields='__all__'
        
   

class ExpenseListSerializer(serializers.ModelSerializer):
    category_name=serializers.CharField(source='category.category_name',read_only=True)
    class Meta:
        model=ExpenseList
        fields='__all__'    

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username']        