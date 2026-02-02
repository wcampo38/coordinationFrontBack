#!/usr/bin/env python
# -*- encoding: utf-8 -*-
"""
Script to create test data in the database
"""

import sys
import os

# Add the backend directory to the path
sys.path.insert(0, os.path.abspath('.'))

from apps import create_app, db
from apps.base.models import Company, Product
from apps.authentication.models import Users
from apps.config import config_dict

def create_test_data():
    """Create test data in the database"""
    # Get config mode from environment or default to Debug
    get_config_mode = 'Debug' if os.getenv('DEBUG', 'False') == 'True' else 'Production'
    app_config = config_dict.get(get_config_mode.capitalize())
    
    app = create_app(app_config)
    
    with app.app_context():
        # Create companies
        print("Creating test companies...")
        company1 = Company(name="Acme Corporation")
        company2 = Company(name="TechNova Inc")
        
        db.session.add(company1)
        db.session.add(company2)
        db.session.commit()
        
        print(f"✓ Created company: {company1.name} (id={company1.id})")
        print(f"✓ Created company: {company2.name} (id={company2.id})")
        
        # Create test users
        print("\nCreating test users...")
        user1 = Users(
            username="alice",
            email="alice@acme.com",
            password="password123",
            company_id=company1.id
        )
        user2 = Users(
            username="bob",
            email="bob@technova.com",
            password="password123",
            company_id=company2.id
        )
        
        db.session.add(user1)
        db.session.add(user2)
        db.session.commit()
        
        print(f"✓ Created user: {user1.username} (company: {user1.company.name})")
        print(f"✓ Created user: {user2.username} (company: {user2.company.name})")
        
        # Create test products
        print("\nCreating test products...")
        product1 = Product(
            name="Laptop",
            comment="High-performance laptop",
            quantity=10,
            company_id=company1.id
        )
        product2 = Product(
            name="Mouse",
            comment="Wireless mouse",
            quantity=50,
            company_id=company1.id
        )
        product3 = Product(
            name="Server",
            comment="Cloud server",
            quantity=5,
            company_id=company2.id
        )
        
        db.session.add(product1)
        db.session.add(product2)
        db.session.add(product3)
        db.session.commit()
        
        print(f"✓ Created product: {product1.name} (company: {product1.company.name})")
        print(f"✓ Created product: {product2.name} (company: {product2.company.name})")
        print(f"✓ Created product: {product3.name} (company: {product3.company.name})")
        
        print("\n✅ Test data created successfully!")

if __name__ == '__main__':
    create_test_data()
