from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from ..forms import OffreForm
from ..models import Offre,Entreprise,Competence
from django.shortcuts import redirect


def liste_offres(request):
    return render(
        request,
        "stages/liste_offres.html",
        {"offres": Offre.objects.select_related("entreprise").prefetch_related("competences",)},
    )


def detail_offre(request, pk):
    offre = get_object_or_404(
        Offre.objects.select_related("entreprise").prefetch_related("competences","candidatures","candidatures__etudiant"),
        pk=pk,
    )
    return render(request, "stages/detail_offre.html", {"offre": offre})

def publier_offre(request: HttpRequest,entreprise_pk)->HttpResponse:
    
    entreprise =get_object_or_404(
        Entreprise,pk=entreprise_pk
    )
    competences =Competence.objects.all()
    if request.method=="POST":
        form=OffreForm(request.POST)
        if form.is_valid():
            offre=form.save(commit=False)
            offre.entreprise=entreprise
            offre.save()
            form.save_m2m()
            return redirect("stages:detail_offre",offre.pk)
        
        # print(request.POST)
        # print(request.POST.getlist("competences"))
        # offre=Offre.objects.create(entreprise=entreprise,
        #                            titre=request.POST["titre"],
        #                            description=request.POST["description"],
        #                            date_debut=request.POST["date_debut"],
        #                            date_fin=request.POST["date_fin"],
        #                            nb_places=request.POST["nb_places"])
        # return HttpResponse("Offre publiée")
    else:    
     form=OffreForm()
    return render(request,
                  "stages/publier_offre.html",{"entreprise":entreprise,"form":form}
                  )