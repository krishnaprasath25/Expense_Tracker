from django.urls import path
from .views import CategoryApiView,CategoryListApiView,ExpenseListApiView,ExpenseApiView
from .views import get_category,login,register_user,add_transaction,add_new_category
from.views import get_amount_details,get_expense_list,view_particular_expense,update_transactions
from.views import delete_expense_list,analytics_chart

urlpatterns=[
    path('category_list/',CategoryListApiView.as_view(),name='category_list'),
    path('category_list/<int:pk>/',CategoryApiView.as_view(),name='category'),
    path('expense_list/',ExpenseListApiView.as_view(),name='expense_list'),
    path('expense_list/<int:pk>/',ExpenseApiView.as_view(),name='expense'),
    # path('get_usersList/',loadUsers,name='load_users'),
    path('get_category_list_forUser/',get_category,name='get_category_for_user'),
    path('login/',login,name='login_user'),
    path('register_user/',register_user,name='register_user_to_database'),
    path('add_transactions/',add_transaction,name='add_new_transaction'),
    path('add_category/',add_new_category,name='add_new_category'),
    path('get_amount_details/',get_amount_details,name='get_amount_details'),
    path('get_expense_list/',get_expense_list,name='get_expense_list'),
    path('view_particular_expense/',view_particular_expense,name='get_particular_expense'),
    path('update_transactions/',update_transactions,name='update_particular_transaction'),
    path('delete_expense_list/',delete_expense_list,name='delete_expense_list'),
    path('get_analytics_data/',analytics_chart,name='analytics_chart_data'),
    

]