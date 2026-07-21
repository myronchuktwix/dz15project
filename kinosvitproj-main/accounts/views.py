from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from .forms import RegisterForm
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from .forms import RegisterForm
from .models import Message
from django.db.models import Q
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = RegisterForm()
    
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/')
    else:
        form = AuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('register')

@login_required(login_url='register')
def chat_view(request, username=None):
    users = User.objects.exclude(id=request.user.id)
    
    active_user = None
    messages = []
    
    if username:
        active_user = get_object_or_404(User, username=username)
        messages = Message.objects.filter(
            Q(sender=request.user, receiver=active_user) | 
            Q(sender=active_user, receiver=request.user)
        ).order_by('timestamp')
        
        if request.method == 'POST':
            content = request.POST.get('content')
            if content.strip():
                Message.objects.create(
                    sender=request.user,
                    receiver=active_user,
                    content=content
                )
                return redirect('chat_with_user', username=active_user.username)

    context = {
        'users': users,
        'active_user': active_user,
        'messages': messages,
    }
    return render(request, 'accounts/chat.html', context)