from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login ,logout
from django.contrib import messages
from .models import Register
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.conf import settings

def signup(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Backend validation
        if not name or not email or not password:
            messages.error(request, "All fields are required.")
            return redirect('login')

        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Enter a valid email address.")
            return redirect('login')

        if len(password) < 6:
            messages.error(request, "Password must be at least 6 characters.")
            return redirect('login')

        if Register.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('login')

        # Save to custom Register model
        Register.objects.create(name=name, email=email, password=password)
        messages.success(request, 'Account Created Successfully !!')
        return redirect('login')
    return render(request, 'login.html')

def login(request):
    # if request.user.is_authenticated:
        if request.method == 'POST':
            email = request.POST.get('email')
            password = request.POST.get('password')

            

        # Check if user exists in your custom model
            users = Register.objects.filter(email=email)
            if users.exists():
                user = users.first()
                # You need to create an authentication system or use Django's auth user
                if user.password == password:
                    print("Logging in user:", user.email)
                    request.session['user_email'] = user.email
                    try:
                        # ✅ Send Login Email Here
                        send_mail(
                            subject='Login Notification',
                            message=f'Hi {user.email}, you have successfully logged into your SweetPal account.',
                            from_email=settings.EMAIL_HOST_USER,
                            recipient_list=[user.email],
                            fail_silently=False,
                        )
                        print("Email sent to:", user.email)
                    except Exception as e:
                        print("Email send failed:", e)

                    return redirect('home')
            messages.error(request, 'Invalid login credentials')
            return redirect('login')

        return render(request, 'login.html')

# Logout View
def logout(request):
    request.session.flush()  # Clears all session data
    messages.success(request, 'Logged out successfully!')
    return redirect('login')
