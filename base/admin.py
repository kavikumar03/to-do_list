from django.contrib import admin
from base.models import emp,activate
from base.models import student

# Register your models here.
#admin.site.register(emp)
admin.site.register(student)


class empadmin(admin.ModelAdmin):
    list_display=['ename','id','esal','ephon','ejob']

class activateadmin(admin.ModelAdmin):
   list_display=['Task']
    
admin.site.register(emp,empadmin)
admin.site.register(activate,activateadmin)




