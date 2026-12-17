
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages


def signup_page(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Account created successfully. Please login.'
            )

            return redirect('login_page')

    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})


def login_page(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('taskpage')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


def logout_page(request):

    if request.method == 'POST':

        logout(request)

    return redirect('home')
