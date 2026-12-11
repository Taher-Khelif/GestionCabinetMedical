from django.contrib import admin
from AppointmentApp.models import appointment

@admin.action(description="update selected appointment")
def confirmAppointment(model, request, queryset):
    queryset.update(status='confirmed')





@admin.register(appointment)
class AppointmentAdminPersonnaliser(admin.ModelAdmin):
    actions=[confirmAppointment]
    list_display=("reason","status","appointment_date","duration_minutes")
    list_filter=("reason","status")
    list_per_page=2
    list_editable=("status","appointment_date")
    search_fields=("reason","status")
    readonly_fields=("created_at",)
    fieldsets=(
        ("doctor/patient", {"fields": ("doctor", "patient") }),
        ("rdv description", {"fields": ("reason", "status") }),
        ("rdv dates", { "fields": ("appointment_date", "duration_minutes") })
    )