from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from .models import Client, Project, Work

class ApiTests(APITestCase):
    def setUp(self):
        get_user_model().objects.create_user(username='tester', password='Test-password-123')
        self.customer = Client.objects.create(name='Клиент', client_type='individual', phone='123')
        self.project = Project.objects.create(client=self.customer, name='Дом', object_type='cottage', address='Адрес', cost=100)
        self.token_url = '/api/token/'

    def authorize(self):
        response = self.client.post(self.token_url, {'username': 'tester', 'password': 'Test-password-123'})
        self.assertEqual(response.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + response.data['access'])
        return response.data

    def test_authentication(self):
        for endpoint in ['clients', 'projects', 'works']:
            self.assertEqual(self.client.get('/api/' + endpoint + '/').status_code, 401)
        self.assertEqual(self.client.post(self.token_url, {'username': 'tester', 'password': 'wrong'}).status_code, 401)
        tokens = self.authorize()
        self.assertEqual(self.client.post('/api/token/refresh/', {'refresh': tokens['refresh']}).status_code, 200)

    def test_crud(self):
        self.authorize()
        cases = [
            ('clients', {'name': 'Компания', 'client_type': 'company', 'phone': '456'}),
            ('projects', {'client': self.customer.pk, 'name': 'Здание', 'object_type': 'building', 'address': 'Адрес', 'cost': '200.00'}),
            ('works', {'project': self.project.pk, 'name': 'Фундамент', 'cost': '50.00'}),
        ]
        for endpoint, data in cases:
            url = '/api/' + endpoint + '/'
            response = self.client.post(url, data, format='json')
            self.assertEqual(response.status_code, 201, response.data)
            detail = url + str(response.data['id']) + '/'
            self.assertEqual(self.client.get(detail).status_code, 200)
            data['name'] = 'Новое название'
            self.assertEqual(self.client.put(detail, data, format='json').status_code, 200)
            self.assertEqual(self.client.patch(detail, {'name': 'Изменено'}, format='json').status_code, 200)
            self.assertEqual(self.client.get(detail).data['name'], 'Изменено')
            self.assertEqual(self.client.delete(detail).status_code, 204)
            self.assertEqual(self.client.get(detail).status_code, 404)

    def test_pagination(self):
        self.authorize()
        for i in range(6):
            Client.objects.create(name=str(i), client_type='individual', phone='123')
            Project.objects.create(client=self.customer, name=str(i), object_type='cottage', address='Адрес', cost=100)
            Work.objects.create(project=self.project, name=str(i), cost=10)
        for endpoint in ['clients', 'projects', 'works']:
            url = '/api/' + endpoint + '/'
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(len(response.data['results']), 5)
            self.assertIsNotNone(response.data['next'])
            self.assertEqual(self.client.get(url + '?page=2').status_code, 200)

    def test_invalid_data(self):
        self.authorize()
        self.assertEqual(self.client.post('/api/clients/', {}).status_code, 400)
        self.assertEqual(self.client.post('/api/projects/', {'client': 999999, 'name': 'Дом', 'object_type': 'cottage', 'address': 'Адрес', 'cost': 100}).status_code, 400)
        self.assertEqual(self.client.post('/api/works/', {'project': 999999, 'name': 'Работа', 'cost': 10}).status_code, 400)

    def test_swagger(self):
        self.assertEqual(self.client.get('/api/docs/').status_code, 200)
        response = self.client.get('/api/schema/', HTTP_ACCEPT='application/vnd.oai.openapi+json')
        self.assertEqual(response.status_code, 200)
        scheme = response.json()['components']['securitySchemes']['jwtAuth']
        self.assertEqual(scheme['scheme'], 'bearer')
        self.assertEqual(scheme['bearerFormat'], 'JWT')
