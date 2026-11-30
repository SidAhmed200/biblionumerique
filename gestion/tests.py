from datetime import date

from django.contrib.auth.models import Permission, User
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase

from .models import Auteur, Emprunt, Livre


def make_book(isbn="978-0-00-000000-1"):
    auteur = Auteur.objects.create(
        nom="Dib", prenom="Mohammed", nationalite="Algérienne", date_naissance=date(1920, 7, 21)
    )
    return Livre.objects.create(
        titre="La Grande Maison", isbn=isbn, date_publication=date(1952, 1, 1), nombre_pages=190, auteur=auteur
    )


class ApiTests(APITestCase):
    def test_list_books(self):
        make_book()
        res = self.client.get("/api/livres/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.data), 1)

    def test_isbn_must_be_unique(self):
        livre = make_book()
        res = self.client.post("/api/livres/", {
            "titre": "Copy", "isbn": livre.isbn, "date_publication": "2000-01-01",
            "nombre_pages": 10, "auteur": livre.auteur.id,
        })
        self.assertEqual(res.status_code, 400)


class WebViewTests(TestCase):
    def test_home_counts_visits(self):
        self.client.get("/")
        res = self.client.get("/")
        self.assertEqual(res.context["visites"], 2)

    def test_create_author_requires_login(self):
        res = self.client.get(reverse("creer_auteur"))
        self.assertEqual(res.status_code, 302)

    def test_create_author_requires_permission(self):
        User.objects.create_user("reader", password="pass12345")
        self.client.login(username="reader", password="pass12345")
        self.assertEqual(self.client.get(reverse("creer_auteur")).status_code, 403)

    def test_librarian_can_create_author(self):
        user = User.objects.create_user("librarian", password="pass12345")
        user.user_permissions.add(Permission.objects.get(codename="add_auteur"))
        self.client.login(username="librarian", password="pass12345")
        self.client.post(reverse("creer_auteur"), {
            "nom": "Djebar", "prenom": "Assia", "nationalite": "Algérienne", "date_naissance": "1936-06-30",
        })
        self.assertTrue(Auteur.objects.filter(nom="Djebar").exists())

    def test_books_by_author(self):
        livre = make_book()
        res = self.client.get(reverse("livres_par_auteur", args=[livre.auteur.id]))
        self.assertEqual(res.status_code, 200)

    def test_loan_listing(self):
        Emprunt.objects.create(nom_lecteur="Amine", livre=make_book(), date_emprunt=date.today())
        self.assertEqual(self.client.get(reverse("liste_emprunts")).status_code, 200)

    def test_loans_by_reader(self):
        Emprunt.objects.create(nom_lecteur="Amine", livre=make_book(), date_emprunt=date.today())
        res = self.client.get(reverse("emprunts_par_utilisateur", args=["Amine"]))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.context["emprunts"]), 1)
