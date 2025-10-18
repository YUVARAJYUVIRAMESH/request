# from django.http import HttpResponse
# from django.shortcuts import render
# from django.template import loader
# from requests import request
# from .models import Member
# # Create your views here.
# def members(request):
#     mymembers=Member.objects.all().values()
#     template=loader.get_template('all_members.html')
#     context={
#         'mymembers': mymembers,
#     }
#     return HttpResponse(template.render(context,request))
# def details(request,id):
#     mymember=Member.objects.get(id=id)
#     template=loader.get_template('details.html')
#     context={
#         'mymember': mymember,   }
#     return HttpResponse(template.render(context,request))

# def main(request):
#     template=loader.get_template('main.html')
#     return HttpResponse(template.render())
# def test(request):
#     template = loader.get_template("template.html")
#     context = {
#         'fruits': ["apple", "banana", "cherry"],
#     }
#     return HttpResponse(template.render(context, request))

from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render
from django.template import loader
from requests import request
from .models import Member

def testing(request):
  mymembers = Member.objects.all().values()
  template = loader.get_template('template.html')
  context = {
    'mymembers': mymembers,
  }
  return HttpResponse(template.render(context, request))
def view(request):
  context={
    "greeting":1
  }
  return render(request,"template.html",context)
