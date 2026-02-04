from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Expense, Income, BudgetEntry
from django.http import JsonResponse,HttpResponse
from django.db.models import Sum
from datetime import date


@login_required(login_url='login_')
def dashboard(request):
    total_income = Income.objects.filter(
        user = request.user
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    total_expense = Expense.objects.filter(
        user = request.user
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    remaining_balance = total_income - total_expense

    return render(request, 'dashboard.html',
        {'total_income' : total_income, 'total_expense' : total_expense, 'balance' : remaining_balance}
    )

@login_required(login_url='login_')
def home(request):
    return render(request, 'home.html')


def register(request):
    if request.method == 'POST':
        f_name = request.POST['first_name']
        l_name = request.POST['last_name']
        email = request.POST['email']
        u_name = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=u_name).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')

        u = User.objects.create(username = u_name, email = email)

        u.set_password(password)

        u.save()


        messages.success(request, "Registration successful.")
        return redirect('dashboard')
    
    return render(request, 'register.html')


def user_login(request):
    if request.method == 'POST':
        u_name = request.POST['username']
        password = request.POST['password']

        user  = authenticate(username = u_name , password = password)

        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login_')
        
    return render(request, 'login_.html')

def logout_(request):
    logout(request)
    return redirect('login_')



# --------------- Expenses-------------------


@login_required(login_url='login_')
def add_expense(request):

    print("REQUEST", request.method)
    if request.method == 'POST':
        amount = request.POST.get('amount')
        category = request.POST.get('category')
        description = request.POST.get('description', '')
        date = request.POST.get('date')


        print(amount, category, description, date)

        Expense.objects.create(
            user = request.user,
            amount = amount,
            category = category,
            description = description,
            date = date
        )

        messages.success(request, "Your expense has been added successfully.")
        return redirect('add_expense')
    return render(request, 'add_expense.html')




@login_required(login_url='login_')
def expense_list(request):
    expenses = Expense.objects.filter(
        user=request.user
    ).order_by('-date')

    total_amount = expenses.aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    return render(
        request,
        'expense_list.html',
        {
            'expenses': expenses,
            'total_amount': total_amount
        }
    )


    return render(request, 'expense_list.html')


# Income View

@login_required(login_url='login_')

def add_income(request):
    if request.method == 'POST':
        Income.objects.create(
            user=request.user,
            source=request.POST.get('source'),
            amount=request.POST.get('amount'),
            frequency=request.POST.get('frequency'),
            is_recurring=True if request.POST.get('is_recurring') else False,
            date=request.POST.get('date')
        )

        messages.success(request, "Income added successfully.")
        return redirect('add_income')

    return render(request, 'add_income.html')



# View Income List

def income_list(request):
    
    incomes = Income.objects.filter(user=request.user)

    return render(request, 'income_list.html', {'incomes': incomes})



# handling the budgets 


def add_budget(request):
    if request.method == "POST":
        category = request.POST.get('category')
        budget_amount = request.POST.get('budget_amount')
        month = request.POST.get('month')

        BudgetEntry.objects.create(
            user=request.user,
            category=category,
            budget_amount=budget_amount,
            month=f"{month}-01"  # convert YYYY-MM to YYYY-MM-01
        )

    return render(request, 'add_budget.html')

# to see in the bar graphs
def budget_dashboard(request):
    today = date.today()
    month_start = today.replace(day=1)

    budgets = BudgetEntry.objects.filter(
        user=request.user,
        month=month_start
    )

    table_data = []
    total_budget = 0
    total_spent = 0

    for b in budgets:
        spent = Expense.objects.filter(
            user=request.user,
            category=b.category,
            date__year=today.year,
            date__month=today.month
        ).aggregate(total=Sum('amount'))['total'] or 0

        remaining_percent = (
            ((b.budget_amount - spent) / b.budget_amount) * 100
            if b.budget_amount > 0 else 0
        )

        table_data.append({
            'category': b.category,
            'budget': b.budget_amount,
            'spent': spent,
            'remaining_percent': round(remaining_percent, 2)
        })

        total_budget += b.budget_amount
        total_spent += spent

    return render(request, 'budget_graphs.html', {
        'table_data': table_data,
        'total_budget': total_budget,
        'total_spent': total_spent
    })


# Transisation history

@login_required(login_url='login_')
def recent_expenses(request):
    search = request.GET.get('search', '')
    today_only = request.GET.get('today')  # checkbox
    today = date.today()

    expenses = Expense.objects.filter(user=request.user)

    # Search by category
    if search:
        expenses = expenses.filter(category__icontains=search)

    # Checkbox filter: today's expenses
    if today_only:
        expenses = expenses.filter(date=today)

    # Sort by date (latest first)
    expenses = expenses.order_by('-date')

    return render(request, 'recent_expenses.html', {
        'expenses': expenses,
        'search': search,
        'today_only': today_only
    })
