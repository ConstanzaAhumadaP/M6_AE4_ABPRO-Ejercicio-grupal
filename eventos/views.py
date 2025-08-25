from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import EventoForm, ParticipanteForm
from .models import Participante

def registrar_evento(request):
    if request.method == 'POST':
        evento_form = EventoForm(request.POST)
        participante_forms = []

        total = int(request.POST.get('total_participantes', 1))
        for i in range(total):
            form = ParticipanteForm({
                'nombre': request.POST.get(f'nombre_{i}'),
                'correo': request.POST.get(f'correo_{i}')
            })
            participante_forms.append(form)

        if evento_form.is_valid() and all(f.is_valid() for f in participante_forms):
            evento = evento_form.save()
            for form in participante_forms:
                participante = form.save(commit=False)
                participante.evento = evento
                participante.save()
            messages.success(request, 'Evento y participantes registrados correctamente.')
            return redirect('registrar_evento')
        else:
            messages.error(request, 'Hay errores en el formulario.')
    else:
        evento_form = EventoForm()
        participante_forms = [ParticipanteForm()]

    return render(request, 'eventos/evento_form.html', {
        'evento_form': evento_form,
        'participante_forms': participante_forms,
        'total_participantes': len(participante_forms)
    })
