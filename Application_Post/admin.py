from django.contrib import admin

# Register your models here.

from .models import Position, Employee, PositionQualifications

class PositionQualificationsInline(admin.TabularInline):
    model = PositionQualifications
    extra = 3   # shows 3 empty rows by default

admin.site.register(Position)
admin.site.register(Employee)

@admin.register(PositionQualifications)
class PositionQualificationsAdmin(admin.ModelAdmin):
    list_display = ('qualifications_name', 'position')
    list_filter = ('position',)