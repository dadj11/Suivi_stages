from django.shortcuts import get_object_or_404, render
from django.http import HttpRequest, HttpResponse
from django.core.exceptions import PermissionDenied
from ..models import Offre,Etudiant,Candidature,TuteurEntreprise
from ..forms import CandidatureForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required,permission_required





def liste_candidtures(request: HttpRequest)->HttpResponse:
    candidatures=Candidature.objects.select_related('offre','etudiant').all()
    print('=============================================')
    print(candidatures)
    return render(request,"stages/liste_candidatures.html",{"candidatures":candidatures})

@login_required
def change_status(request: HttpRequest,candidature_pk,)->HttpResponse:
    user =request.user
    if not TuteurEntreprise.objects.filter(user=user).exists():
        raise PermissionDenied
    candidature=get_object_or_404(
        Candidature.objects.select_related('offre').filter(
            offre__entreprise__tuteurs__user=user
        ).distinct(),
        pk=candidature_pk,
    )
    if request.method=="POST":
          status=request.POST["status"]
          print(status)
          if(status=="reffuser"):
              candidature.statut="REFFUSER"
          if(status=="accepter"):
              candidature.statut="ACCEPTER"
          candidature.save()
    return redirect("stages:detail_offre",candidature.offre.pk)
@login_required 
@permission_required("stages.add_candidature", raise_exception=True)
def candidater(request: HttpRequest,offre_pk)->HttpResponse:
    user =request.user
    
    etudiant= get_object_or_404(Etudiant,user=user)
    offre=get_object_or_404(Offre,pk=offre_pk)
    
    if request.method=="POST":
        form=CandidatureForm(request.POST)
        if form.is_valid():
            candidature=form.save(commit=False)
            candidature.offre=offre
            candidature.etudiant=etudiant
            candidature.save()
            return redirect("stages:detail_offre",offre.pk)
    else:    
     form=CandidatureForm()
    return render(request,"stages/create_candidature.html",{"etudiant":etudiant,'offre':offre,"form":form})