from django.contrib import admin
from AccountApp.models import User,Doctor,Patient,specialty
from AppointmentApp.models import appointment
class AppointmentStackedInline(admin.StackedInline):
    model = appointment
    extra=1
class DoctorAdmin(admin.ModelAdmin):
    inlines=[AppointmentStackedInline]
    list_display=("first_name","last_name","username","email","phone")
    list_filter=("specialities",)
    search_fields=("first_name","last_name","username","email")


admin.site.register(User)
admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Patient)
admin.site.register(specialty)
# Register your models here.


# Register your models here.
