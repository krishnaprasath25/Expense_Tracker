from django.shortcuts import render
from .models import Category,ExpenseList,User
from .serializers import CategorySerializer, ExpenseListSerializer,UserSerializer
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from datetime import datetime
from django.shortcuts import get_object_or_404



class CategoryListApiView(generics.ListCreateAPIView):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer

class CategoryApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer
    lookup_field='pk'

class ExpenseListApiView(generics.ListCreateAPIView):
    queryset=ExpenseList.objects.all()
    serializer_class=ExpenseListSerializer

class ExpenseApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset=ExpenseList.objects.all()
    serializer_class=ExpenseListSerializer  
    lookup_field='pk'


#########################################################################################

#login 
@api_view(['POST'])
def login(request):

    req_username=request.data.get('username')
    req_password=request.data.get('password')

    if not all([req_username , req_password ]) :
        return Response({'error':'missing login credentials'},status=status.HTTP_400_BAD_REQUEST)
    
    user=authenticate(username=req_username,password=req_password)

    if user :
        return Response({'message':'login successful'},status=status.HTTP_200_OK)
    else :
        return Response({'error':'invalid user credentials'},status=status.HTTP_401_UNAUTHORIZED)
    
#Regisete user

@api_view(['POST'])

def register_user(request):
    req_name=request.data.get('name')
    req_email=request.data.get('email')
    req_password=request.data.get('password')


    if not all([req_name,req_email,req_password]):
        return Response({'error':'Missing  required parameters'},status=status.HTTP_400_BAD_REQUEST)
    
    # checking for if there is existing user
    existing_user=User.objects.filter(email=req_email).exists()

    if existing_user:
        return Response({'error':'user already exist try different credentials'},status=status.HTTP_406_NOT_ACCEPTABLE)

    username=req_name.replace(" ","").lower()
    user=User.objects.create_user(username=username,email=req_email,password=req_password)

    return Response({'message':'user registered Successuflly'},status=status.HTTP_201_CREATED)


#load the users form model
# @api_view(['GET'])
# def loadUsers(request):
#     users_list=User.objects.values_list('username',flat=True)
    

#     return Response(list(users_list),status=status.HTTP_200_OK)   

#load category for selected user

@api_view(['GET'])
def get_category(request):
    user_name=request.GET.get('username')
    req_tran_category_type=request.GET.get('tran_category_type').strip()
    print("req_category_type",req_tran_category_type)

    if not all([user_name,req_tran_category_type]):
        return Response({'error:missing required parameters'},status=status.HTTP_400_BAD_REQUEST)

    category_list=Category.objects.filter(user__username=user_name,category_type=req_tran_category_type).values_list('category_name',flat=True)
    
    if not category_list:
        return Response({'error':'failed to load categories'},status=status.HTTP_404_NOT_FOUND)

    return Response(list(category_list),status=status.HTTP_200_OK)


#add transaction

@api_view(['POST'])

def add_transaction(request):
    user=request.data.get('user')
    transaction_type=request.data.get('transaction_type')
    category=request.data.get('category')
    notes=request.data.get('notes','')
    amount=request.data.get('amount')
    date_str=request.data.get('date')

    if not all([user,transaction_type,category,amount,date_str]):
        return Response({'error':'missing required parameters'},status=status.HTTP_400_BAD_REQUEST)
    
    
    try:
        date=datetime.strptime(date_str,'%Y-%m-%d').date()

    except(ValueError,TypeError):
        return Response({'error':'invalid date format expected in yyyy-mm-dd'},status=status.HTTP_400_BAD_REQUEST)    

    user_instance=User.objects.get(username=user)

    if not user_instance:
        return Response({'error':'user doesnt exist'},status=status.HTTP_404_NOT_FOUND)
    

    category_instance=Category.objects.get(category_name=category,user=user_instance.id)

    if not category_instance:
        return Response({'error':'category does not  exist'},status=status.HTTP_404_NOT_FOUND)
    

   
    
    req_data={
        "user":user_instance.id,
        "type":transaction_type,
        "category":category_instance.id,
        "description":notes,
        "amount":amount,
        "date":date
    }
    

    serializer=ExpenseListSerializer(data=req_data)

    if serializer.is_valid():
        serializer.save()

        return Response(serializer.data,status=status.HTTP_201_CREATED)
    else:
        return Response({'error':'error occured why making transaction'},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['POST'])
def add_new_category(request):
    req_user=request.data.get('user')
    req_new_category=request.data.get('category')
    req_category_type=request.data.get('category_type')

    if not all([req_user,req_new_category,req_category_type]):
        return Response({'error':'Missing required parameters'},status=status.HTTP_400_BAD_REQUEST)



    user_instance=User.objects.get(username=req_user)

    #check if the category is already present  

    check_category=req_new_category.strip().lower()

    if Category.objects.filter(user=user_instance.id,category_name__iexact=check_category).exists(): 
        return Response({'error':'The category already exist'},status=status.HTTP_409_CONFLICT)

    
        
    
    

    req_data={

        "user":user_instance.id,
        "category_name":req_new_category.capitalize(),
        "category_type":req_category_type
    }   

    serializer=CategorySerializer(data=req_data) 

    if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
    else:
        return Response({'error':'Error occured while creating new category'},status=status.HTTP_422_UNPROCESSABLE_ENTITY)
    


@api_view(['GET'])

def get_amount_details(request):

    try:
        req_user=request.GET.get('user')
        start_month_str=request.GET.get('start_month')
        end_month_str=request.GET.get('end_month')
        start_date_str=request.GET.get('startDate','')
        end_date_str=request.GET.get('endDate','')
        mode=request.GET.get('mode','')

        user_instance=User.objects.filter(username=req_user).first()

        if not user_instance:
            return Response({'error':'user doesnt exist'},status=status.HTTP_404_NOT_FOUND)
        
        response_data={}

        if mode:
            if not all([start_date_str,end_date_str]):
                return Response({'error':'missing startDate and endDate'},status=status.HTTP_400_BAD_REQUEST)
            
            

            try:
                start_date=datetime.strptime(start_date_str,'%Y-%m-%d').date()
                end_date=datetime.strptime(end_date_str,'%Y-%m-%d').date()
            except ValueError:
                return Response({'error':'invalid start end date format'},status=status.HTTP_400_BAD_REQUEST)
            
            matched_rows=ExpenseList.objects.filter(user=user_instance,date__range=(start_date,end_date)).values('type','amount','date','created_at')

            if not matched_rows:
                return Response({'error':'no records exists for the date'},status=status.HTTP_404_NOT_FOUND)
            
            #serializer=ExpenseListSerializer(records,many=True)

            response_data['custom_data']=list(matched_rows)
            
            

        
        if not all([start_month_str,end_month_str]):
            return Response({'error':'missing required parameter parameter'},status=status.HTTP_400_BAD_REQUEST)
        
       
        
            
        try:
            start_month_date=datetime.strptime(start_month_str,'%Y-%m-%d').date()
            end_month_date=datetime.strptime(end_month_str,'%Y-%m-%d').date()
        except ValueError:
            return Response({'error':'invalid date format'},status=status.HTTP_400_BAD_REQUEST)

            
        records=ExpenseList.objects.filter(user=user_instance,date__range=(start_month_date,end_month_date)).values('type','amount','date','created_at')
        
        response_data['month_data']=list(records)

        if not response_data.get('month_data') and not response_data.get('custom_data'):
            return Response({'error':'no records exists for the user for the selected date'},status=status.HTTP_404_NOT_FOUND)
            
          
        return Response(response_data,status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({'error':f'Internal servaer error :{str(e)}'},status=status.HTTP_500_INTERNAL_SERVER_ERROR)

#############################################################################################################


@api_view(['GET'])
def get_expense_list(request):

    try:
        
        transaction_type=request.GET.get('transaction_type')
        user=request.GET.get('user')
        start_str=request.GET.get('startDate',)
        end_str=request.GET.get('endDate','')

        print(f'start date={start_str} and end={end_str} and user ={user} and ttype={transaction_type}'  )

        if not all([transaction_type,user,start_str,end_str]):
            return Response({'error':'missing required parameters'},status=status.HTTP_400_BAD_REQUEST)
        
        # if (start_str and not end_str) or (not start_str and end_str) :
        #     return Response({'error':'missing startDate or endDate parameter'},status=status.HTTP_400_BAD_REQUEST)
        
        #converting date_str to dateString

        

        try:
            startDate=datetime.strptime(start_str,'%Y-%m-%d').date()

            endDate=datetime.strptime(end_str,'%Y-%m-%d').date()

        except ValueError:
            return Response({'error':"invalid date format expected in YYYY-MM-DD format"},status=status.HTTP_400_BAD_REQUEST)    

        
        user_instance=User.objects.get(username=user)

        if not user_instance:
            return Response({'error':'invalid user'},status=status.HTTP_401_UNAUTHORIZED)
        
        
        records=None
        if transaction_type.lower()=="all":
            records=ExpenseList.objects.filter(user=user_instance,date__range=(startDate,endDate))

        else:
            records=ExpenseList.objects.filter(user=user_instance,type=transaction_type,date__range=(startDate,endDate))


        if not records:
            return Response({'error':'no matching reconeds found for the given date'},status=status.HTTP_404_NOT_FOUND)
                

        serializer=ExpenseListSerializer(records,many=True)

        return Response(serializer.data,status=status.HTTP_200_OK)
   
    except Exception as e:
        return Response({'error':f'An unexpected error occured :str{(e)}'},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
       

##################################################################################################################

@api_view(['GET'])

def view_particular_expense(request):
    try:
        expense_id=request.GET.get('expense_id')
        user=request.GET.get('user')

        if not all([expense_id,user]):
            return Response({'error':'missing expense id or user parameter'},status=status.HTTP_400_BAD_REQUEST)
        
        try:

            user_instance=User.objects.get(username=user)
        except User.DoesNotExist:
            return Response({'error': 'Invalid user name'}, status=status.HTTP_404_NOT_FOUND)
    

        if not user_instance:
            return Response({'error':'invalid user name'},status=status.HTTP_400_BAD_REQUEST)
        
        try:
            expense_record = ExpenseList.objects.get(user=user_instance, id=expense_id)
        except ExpenseList.DoesNotExist:
            return Response({'error': 'No record found for this expense ID'}, status=status.HTTP_404_NOT_FOUND)


        if not expense_record:
            return Response({'error':'no record found for this expense id '},status=status.HTTP_404_NOT_FOUND)
        
        serializer=ExpenseListSerializer(expense_record)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    except Exception as e:
        return Response({'error':f'An unexpected error occured: {str(e)}'},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

@api_view(['POST'])
def update_transactions(request):
    try:
        user=request.data.get('user')
        expense_id=request.data.get('expense_id')
        amount=request.data.get('amount','')
        date=request.data.get('date','')
        transaction_type=request.data.get('type','')
        category_name=request.data.get('category_name')

        print(user,expense_id,amount,date,transaction_type,category_name)


        if not all([user,expense_id]):
            return Response({'error','user or expense_id is missing'},status=status.HTTP_400_BAD_REQUEST)
        


        user_instance=User.objects.get(username=user)

        expense_instance=ExpenseList.objects.get(user=user_instance,id=expense_id)
        if not expense_instance:
            return Response({'error','no expense instance was found'},status=status.HTTP_404_NOT_FOUND)
        

        

        req_data={
            "user":user_instance.pk,
            "id":expense_id,
            "amount":amount,
            "date":date,
            "type":transaction_type,
        }

        serializer=ExpenseListSerializer(expense_instance,data=req_data,partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            print(serializer.errors)
    except Exception as e:
        return Response({'error',f'error occured while updateing the transaction {str(e)}'},status=status.HTTP_500_INTERNAL_SERVER_ERROR)        


@api_view(['DELETE'])

def delete_expense_list(request):

    user=request.GET.get('user')
    expense_id=request.GET.get('expense_id')

    print(user,expense_id)

    if not all([user,id]):
        return Response({'error','missing user and the expense_id parameter'},status=status.HTTP_400_BAD_REQUEST)
    
    user_instance=get_object_or_404(User,username=user)
    expense_instance=get_object_or_404(ExpenseList,user=user_instance,id=expense_id)

    expense_instance.delete()

    return Response({'message','list deleted successfully'},status=status.HTTP_204_NO_CONTENT)

#function to sumup the money for the category and by date

import pandas as pd

def calculate_amt_by_date(data):

    print("raw data",data)
    
    df=pd.DataFrame(data)
    print(df.head())

    #converting the date in df to real date
    df['date']=pd.to_datetime(df['date'])

    result=df.groupby(['date','type'])['amount'].sum().unstack(fill_value=0).reset_index()

    # converting date to string 
    result['date']=result['date'].dt.strftime('%y-%m-%d')

    if "Income" not in result.columns:
        result['Income']=0
    if "Expense" not in result.columns:
        result['Expense']=0

    return result.to_dict(orient='records')
    

@api_view(['GET'])       
def analytics_chart(request):
    try:
        date_range=request.GET.get('date_range')       
        transaction_type=request.GET.get('transaction_type')

        if not all([date_range,transaction_type]):
            return Response({'error':'Missing date range or transaction type'},status=status.HTTP_400_BAD_REQUEST)
        
        start_str,end_str=date_range.split(' - ')

        #parsing to actual date
        try:
            start_date=datetime.strptime(start_str,'%Y-%m-%d').date()
            end_date=datetime.strptime(end_str,'%Y-%m-%d').date()
        except ValueError:
            return Response({'error':'date is not in the expected y-m-d format'},status=status.HTTP_400_BAD_REQUEST)    
        
        #getting the records
        if transaction_type.lower()=='all':
            records=ExpenseList.objects.filter(date__range=(start_date,end_date))
        else:
            records=ExpenseList.objects.filter(date__range=(start_date,end_date),type=transaction_type)
        
    

        if not records:
            return Response({'error':'no records found for the specific date range and transaction type'})
        
        #date wise total
        result=calculate_amt_by_date(records.values('type','date','amount'))

        return Response(result,status=status.HTTP_200_OK)
    
    except Exception as e:
        return Response({'error':f'an unexpected error occured {str(e)}'},status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# Create your views here.
