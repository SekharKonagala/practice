from django.shortcuts import redirect
def checkuser(fun):
    def innerfun(req):
        if req.user.is_superuser == True:
            return fun(req)
        else:
            return redirect('selecturl',pno=1)
    return innerfun