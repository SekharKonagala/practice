from django.core.exceptions import ValidationError
from django.shortcuts import redirect
from django.contrib import messages
class CustomMiddleware:
    def __init__(self,fun):
        self.get_response=fun
    def __call__(self,request):
        # validate request
        if request.method=='POST' and 'db/insert' in request.path_info:
            if int(request.POST['esal'])<0:
                messages.error(request,'Negative values are not allowed')
                return redirect('selecturl')
        resp=self.get_response(request)   
        # validate response
        print('response validation')
        return resp
