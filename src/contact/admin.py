from django.contrib import admin
from .models import ContactMassege

@admin.register(ContactMassege)
class ContactMessageAdmin(admin.ModelAdmin):
    # عرض الحقول في الجدول الرئيسي
    list_display = ('name', 'email', 'subject', 'is_read', 'created_at')
    
    # فلترة الرسائل حسب المقروء وغير المقروء والتاريخ
    list_filter = ('is_read', 'created_at')
    
    # إمكانية تعليم الرسالة كـ مقروءة مباشرة من الجدول
    list_editable = ('is_read',)
    
    # شريط البحث في اسم المرسل، إيميله، وعنوان أو نص الرسالة
    search_fields = ('name', 'email', 'subject', 'message')
    
    # جعل جميع الحقول داخل صفحة تفاصيل الرسالة للقراءة فقط (تعطيل التعديل) 
    # لأن رسالة المرسل لا يجب تعديلها لحفظ الأمان والـ Integrity
    # readonly_fields = ('name', 'email', 'subject', 'message', 'created_at', 'updated_at')