from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token

class RegisterTestCase(APITestCase):
    def test_register_user(self):
        data = {
            'username': 'testcast',
            'email': 'testcast@example.com',
            'password': 'strongpassword123',
            'password2': 'strongpassword123',
        }
        response = self.client.post(reverse('register'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
            
class LogoutTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testcast', password='strongpassword123')
        self.token = Token.objects.create(user=self.user)
        
    def test_login(self):
        data = {
            'username': 'testcast',
            'password': 'strongpassword123',
        }
        
        response = self.client.post(reverse('login'), data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_logout(self):
        self.token = Token.objects.get(user__username='testcast')
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)