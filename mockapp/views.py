from django.shortcuts import render, redirect,HttpResponse
from mockapp.forms import UserForm, ExpenseForm
from mockapp.models import User, Expense
from django.db.models import Sum

# Create your views here.

def home(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('exp')  
        return render(request, 'home.html', {'form': form})  
    else:
        form = UserForm()
        return render(request, 'home.html', {'form': form})
       

    

def exp(request):
    user = User.objects.all()
    expenses = Expense.objects.all() 
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            price = form.cleaned_data['price']
            for i in user:
                if i.name == form.cleaned_data['name'].name:
                    if i.principal_amount >= price:
                        i.principal_amount -= price
                        i.save()
                        form.save()
                        return redirect('exp')
                    else:
                        return HttpResponse("Insufficient Principal Amount")
        return render(request, 'exp.html', {'form': form, 'expenses': expenses})
    else:
        form = ExpenseForm()
        return render(request, 'exp.html', {'form': form, 'expenses': expenses})                                           

    
def edit(request, id):
    expense = Expense.objects.get(id=id)
    if request.method == 'POST':
        new_value = int(request.POST.get('name'))
        if new_value > expense.price:
            difference = new_value - expense.price
            user = expense.name
            if user.principal_amount >= difference:
                user.principal_amount -= difference
                user.save()
                expense.price = new_value
                expense.save()
                return redirect('exp')
            else:
                return HttpResponse("Insufficient Principal Amount")
        elif new_value < expense.price:
            difference = expense.price - new_value
            user = expense.name
            user.principal_amount += difference
            user.save()
            expense.price = new_value
            expense.save()
            return redirect('exp')
    
    return render(request, 'edit.html', {'expense': expense})


def delete(request, id):
    expense = Expense.objects.get(id=id)
    if request.method == 'POST':
        user = expense.name
        user.principal_amount += expense.price
        user.save()
        expense.delete()
        return redirect('exp')
    return render(request, 'delete.html', {'expense': expense})



def expcat(request):
    expense= Expense.objects.all()
    fd=0
    tr=0
    sh=0
    hl=0
    ms=0
    for i in expense:
        if i.category=="food":
            fd+=i.price
        elif i.category=="travel":
            tr+=i.price
        elif i.category=="shopping":
            sh+=i.price
        elif i.category=="health":
            hl+=i.price
        else:
            ms+=i.price
    return render(request, 'expcat.html', {'fd':fd,'tr':tr,'sh':sh,'hl':hl,'ms':ms})
    
    