from django.shortcuts import render, redirect
from .forms import CandidatForm

def inscription_view(request):
    if request.method == 'POST':
        form = CandidatForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return render(request, 'confirmation.html')
    else:
        form = CandidatForm()
    return render(request, 'inscription.html', {'form': form})
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import Candidat

def recu_pdf(request, candidat_id):
    candidat = Candidat.objects.get(id=candidat_id)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="recu_{candidat.nom}.pdf"'
    p = canvas.Canvas(response)
    p.drawString(100, 800, f"Reçu d'inscription - ESATIC")
    p.drawString(100, 770, f"Nom : {candidat.nom}")
    p.drawString(100, 750, f"Prénoms : {candidat.prenoms}")
    p.drawString(100, 730, f"Niveau d'étude : {candidat.niveau_etude}")
    p.drawString(100, 710, f"Concours souhaité : {candidat.concours_souhaite}")
    p.drawString(100, 690, f"Date : {candidat.date_inscription.strftime('%d/%m/%Y')}")
    p.showPage()
    p.save()
    return response

