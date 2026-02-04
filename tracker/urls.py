from django.urls import path
from .views import *

urlpatterns = [
    path('register', register, name = "register"),
    path('', user_login , name = 'login_'),
    path('home/', home , name = 'home'),
    path('logout_/', logout_, name = 'logout_'),

    path('dashboard', dashboard, name = 'dashboard'),
    path('add_expense/', add_expense, name = 'add_expense'),
    path('expense_list/', expense_list, name = 'expense_list'),
    path('add_income/', add_income, name = 'add_income'),
    path('income_list/', income_list, name = 'income_list'),
    path('add_budget/', add_budget, name = 'add_budget'),
    path('budget_dashboard/', budget_dashboard, name = 'budget_dashboard'),
    path('recent_expenses/', recent_expenses , name = 'recent_expenses')
]