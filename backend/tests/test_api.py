#!/usr/bin/env python
# -*- encoding: utf-8 -*-
"""
Test suite for Product API endpoints
"""

import sys
import os
import pytest
import json

# Add the backend directory to the path
sys.path.insert(0, os.path.abspath('.'))

from apps import create_app, db
from apps.base.models import Company, Product
from apps.authentication.models import Users
from apps.config import config_dict


@pytest.fixture
def app():
    """Create application for testing"""
    app_config = config_dict.get('Debug')
    app = create_app(app_config)
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.app_context():
        db.create_all()
        # Create test data
        company = Company(name="Test Company")
        db.session.add(company)
        db.session.commit()
        
        product1 = Product(name="Test Product 1", comment="Test", quantity=5, company_id=company.id)
        product2 = Product(name="Test Product 2", comment="Test 2", quantity=10, company_id=company.id)
        db.session.add(product1)
        db.session.add(product2)
        db.session.commit()
    
    yield app
    
    with app.app_context():
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()


class TestProductEndpoints:
    """Test Product API endpoints"""
    
    def test_get_all_products(self, client):
        """Test getting all products"""
        response = client.get('/api/product/')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'data' in data
        assert len(data['data']) == 2
        assert data['data'][0]['name'] == 'Test Product 1'
    
    def test_get_product_by_id(self, client):
        """Test getting a product by ID"""
        response = client.get('/api/product/1')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == 1
        assert data['name'] == 'Test Product 1'
        assert data['quantity'] == 5
    
    def test_get_product_not_found(self, client):
        """Test getting a product that doesn't exist"""
        response = client.get('/api/product/999')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data is None
    
    def test_create_product(self, client):
        """Test creating a new product"""
        payload = {
            'name': 'New Product',
            'comment': 'New comment',
            'quantity': 20,
            'company_id': 1
        }
        response = client.post(
            '/api/product/',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['name'] == 'New Product'
        assert data['quantity'] == 20
    
    def test_update_product(self, client):
        """Test updating a product"""
        payload = {
            'name': 'Updated Product',
            'quantity': 15
        }
        response = client.put(
            '/api/product/1',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['name'] == 'Updated Product'
        assert data['quantity'] == 15
    
    def test_delete_product(self, client):
        """Test deleting a product"""
        response = client.delete('/api/product/1')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        
        # Verify deletion
        response = client.get('/api/product/1')
        data = json.loads(response.data)
        assert data is None


class TestCompanyEndpoints:
    """Test Company API endpoints"""
    
    def test_get_all_companies(self, client):
        """Test getting all companies"""
        response = client.get('/api/company/')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'data' in data
        assert len(data['data']) >= 1
    
    def test_get_company_by_id(self, client):
        """Test getting a company by ID"""
        response = client.get('/api/company/1')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == 1
        assert data['name'] == 'Test Company'
    
    def test_create_company(self, client):
        """Test creating a new company"""
        response = client.post(
            '/api/company/',
            data={'name': 'New Company'}
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['name'] == 'New Company'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
