

# Register your models here.
# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin
# from .models import CustomUser

# admin.site.register(CustomUser, UserAdmin)

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (

    (
        "Additional Information",

        {
            "fields": (
                "phone_number",
                "date_of_birth",
                "profile_picture",
            )
        },
    ),

)
    
admin.site.register(
    CustomUser,
    CustomUserAdmin
)