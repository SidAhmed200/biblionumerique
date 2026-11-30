from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.contrib.auth import logout
from django.shortcuts import redirect

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'  # emplacement standard
    redirect_authenticated_user = True  # evite que les utilisateurs connectes voient la page de login
    next_page = reverse_lazy('accueil')  # redirection apres connexion reussie

    # Optionnel : personnalisation du contexte
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Connexion a la bibliotheque"
        return context

def logout_view(request):
    logout(request)
    return redirect('comptes:login')
