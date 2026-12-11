import bleach
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.http import HttpResponseForbidden,HttpResponseBadRequest
from django.views.decorators.http import require_POST
from django.utils.html import escape
from .models import Document,Share

def register(request):
    form=UserCreationForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        login(request,form.save()); return redirect('/')
    return render(request,'auth.html',{'form':form,'heading':'Create account'})
@login_required
def dashboard(request):
    return render(request,'dashboard.html',{'owned':Document.objects.filter(owner=request.user).order_by('-updated'),'shared':Share.objects.filter(user=request.user).select_related('document')})
@login_required
@require_POST
def create(request):
    d=Document.objects.create(owner=request.user); return redirect('editor',pk=d.pk)
@login_required
@require_POST
def upload(request):
    f=request.FILES.get('file')
    if not f or not f.name.lower().endswith(('.txt','.md')) or f.size>1024*1024: return HttpResponseBadRequest('Choose a TXT or MD file under 1 MB.')
    try: content=f.read().decode('utf-8')
    except UnicodeDecodeError: return HttpResponseBadRequest('File must be UTF-8 text.')
    d=Document.objects.create(owner=request.user,title=f.name[:160],content='<p>'+str(escape(content)).replace('\n','<br>')+'</p>'); return redirect('editor',pk=d.pk)
@login_required
def editor(request,pk):
    d=get_object_or_404(Document,pk=pk); owner=d.owner_id==request.user.id
    share=Share.objects.filter(document=d,user=request.user).first()
    if not owner and not share: return HttpResponseForbidden('Access denied')
    editable=owner or share.role=='editor'
    if request.method=='POST':
        if not editable: return HttpResponseForbidden('Read only')
        title=request.POST.get('title','').strip(); content=request.POST.get('content','')
        if not title or len(title)>160 or len(content)>500000: return HttpResponseBadRequest('Invalid title or content length')
        d.title=title; d.content=bleach.clean(content,tags=['p','br','strong','b','em','i','u','h1','h2','h3','ul','ol','li','div'],strip=True); d.save(); return redirect('editor',pk=pk)
    return render(request,'editor.html',{'doc':d,'owner':owner,'editable':editable})
@login_required
@require_POST
def share_doc(request,pk):
    d=get_object_or_404(Document,pk=pk,owner=request.user)
    u=User.objects.filter(username=request.POST.get('username','').strip()).first(); role=request.POST.get('role')
    if not u or u==request.user or role not in ('viewer','editor','remove'): return HttpResponseBadRequest('Enter another registered username and valid role.')
    if role=='remove': Share.objects.filter(document=d,user=u).delete()
    else: Share.objects.update_or_create(document=d,user=u,defaults={'role':role})
    return redirect('editor',pk=pk)
@login_required
@require_POST
def delete(request,pk):
    get_object_or_404(Document,pk=pk,owner=request.user).delete(); return redirect('/')
