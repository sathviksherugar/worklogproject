from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import WorkLog

@login_required
def dashboard(request):
    logs = WorkLog.objects.filter(user=request.user)
    return render(request, 'worklogapp/dashboard.html', {'logs': logs})


@login_required
def add_log(request):
    if request.method == 'POST':
        WorkLog.objects.create(
            user=request.user,
            title=request.POST['title'],
            description=request.POST['description'],
            hours_spent=request.POST['hours'],
            work_date=request.POST['work_date']
        )
        return redirect('dashboard')

    return render(request, 'worklogapp/add_log.html')
