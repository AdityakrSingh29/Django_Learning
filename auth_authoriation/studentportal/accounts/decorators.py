from django.shortcuts import redirect

def admin_required(view_func):

    def wrapper(request, *args, **kwargs):

        if request.user.groups.filter(name="Admin").exists():
            return view_func(request, *args, **kwargs)

        return redirect("home")

    return wrapper

def teacher_required(view_func):

    def wrapper(request, *args, **kwargs):

        if request.user.groups.filter(name="Teacher").exists():
            return view_func(request, *args, **kwargs)

        return redirect("home")

    return wrapper

def student_required(view_func):

    def wrapper(request, *args, **kwargs):

        if request.user.groups.filter(name="Student").exists():
            return view_func(request, *args, **kwargs)

        return redirect("home")

    return wrapper