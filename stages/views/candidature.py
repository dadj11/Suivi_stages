from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from ..models import Offre,Etudiant,Candidature
from ..forms import CandidatureForm
from django.shortcuts import redirect





def liste_candidtures(request: HttpRequest)->HttpResponse:
    candidatures=Candidature.objects.select_related('offre','etudiant').all()
    print('=============================================')
    print(candidatures)
    return render(request,"stages/liste_candidatures.html",{"candidatures":candidatures})

def change_status(request: HttpRequest,candidature_pk,)->HttpResponse:
    candidature=get_object_or_404(Candidature.objects.select_related('offre'),pk=candidature_pk)
    if request.method=="POST":
          status=request.POST["status"]
          print(status)
          if(status=="reffuser"):
              candidature.statut="REFFUSER"
          if(status=="accepter"):
              candidature.statut="ACCEPTER"
          candidature.save()
    return redirect("stages:detail_offre",candidature.offre.pk)
def candidater(request: HttpRequest,etudiant_pk,offre_pk)->HttpResponse:
    etudiant= get_object_or_404(Etudiant,pk=etudiant_pk)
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