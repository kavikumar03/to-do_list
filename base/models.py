from django.db import models

# Create your models here.

#python manage.py makemigrations ->py to sql convert 
#python manage.py salmigrate  base file name
#python manage.py migrate->to act all sql querys in database
#python manage.py shell  ->using crud opertion 

"""admin.site.register(activate)""" #acitvate to admin 

"using crud opertion "
#python manage.py shell
#import the table
#from appname.models import classname

"create file "
#objects=classname(fil1=value,field2=value2,.......)
#obj.save()
#&
"""classname.objects.create (field1=values,fil=vlaue)"""


"""sec step"""
#python manage.py shell
#from appname.models import classname
#classname .objects.create(col=1,col=2)

"it want to read only one record------>"#var=classname.objects.get(fil=val)
"it read's multiple records -------->"#var=classname.objects.filter(filed=value)
"it is using read all data------>"#var=classname.objects.all()
"#var[0].ename------->data.esal.ena"#--->__dict__

"using get() used to get only one recods"
#python manage.py shell 
#from appname.models  import cname
#var=classname.object.get(fil=val)
#var.ename------->data.esal

"modifying "
#python manage.py shell
#from appname.models import cname
#var=classname.objects.get(fill=values)
#var.colname=values
#var.save()

"delete"
#python manage.py shell
#from appname.models import cname
#var=classname.objects.get(fill=values)
#var.delete()



"eg--->var=emp.objects.filter(esal__lt=30000)"
#less------> "<"
"field__lt=values"
#greater---->">"
"field__gt=values"
#>=
"field__gte=values"
#<=
"field__lte=values"

"var=emp.objects.filter(ename__startswith='k')  "
#startwith 
"field__startswith=values"

"var=emp.objects.filter(ename__endswith='k')"  
#endwith
"field__endswith=values"

#contains
"fiels__contains=values"


#pass to conditions
"eg----> emp.objects.filter(ejob='dev') and emp.objects.filter(esal=20000)"

#pass more than two 
"from django.db.models import Q"
"emp.objects.filter( Q(ejob='dev') | Q(esal=20000)  )"  



"create superuser"

#python manage.py createsuperuser















class emp(models.Model):
    ename=models.CharField()
    eid=models.IntegerField()
    esal=models.FloatField(default=0)
    ephon=models.IntegerField(default=0)
    ejob=models.CharField(default=0)
    
    


class student(models.Model):
    Sname=models.CharField()
    Sid=models.IntegerField()
    Sph=models.IntegerField()
    Sdob=models.DateField()
    Sage=models.IntegerField(default=0)

class mock(models.Model):
    Btach=models.IntegerField()





class activate(models.Model):
    Task=models.CharField(max_length=100)
    is_completed=models.BooleanField(default=False)
    create=models.DateField(auto_now_add=True)
    update=models.DateField(auto_now=True)
    
    def __str__(self):
        return self.Task
