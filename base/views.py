from django.shortcuts import render,redirect
from django.http import HttpResponse
from base.models import activate

# Create your views here.
def main(request):
    content={
        'incomplete':activate.objects.filter(is_completed=False),
        'complete':activate.objects.filter(is_completed=True)
    }
    return render(request,'main.html',content) 


def delete_rec(request,pk):
    data=activate.objects.get(id=pk)
    data.delete()
    return redirect('main')


def complete_rec(request,pk):
    val=activate.objects.get(id=pk)
    val.is_completed=True
    val.save()
    return redirect('main')


def incomplete_rec(request,pk):
    val=activate.objects.get(id=pk)
    val.is_completed=False
    val.save()
    return redirect('main')



def add(request):
    if request.method=='POST':
        data=request.POST['task']
        activate.objects.create(Task=data)
        return redirect('main')
    
def pencil(request):
    return HttpResponse('Main')



def edit(request,id):
    record=activate.objects.get(id=id)
    if request.method=='POST':
        record.Task=request.POST['message']
        record.save()
        return redirect('main')
    else:
        context={
        'record':activate.objects.get(id=id)
    }
    return render(request,'edit.html',context)
       



    

