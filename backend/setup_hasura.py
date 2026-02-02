#!/usr/bin/env python3
"""
Configure Hasura roles and permissions for Company and Product tables
"""

import requests
import json
import time

HASURA_URL = "http://hasura_tp_coord_front_back:8080"
HASURA_ADMIN_SECRET = "myadminsecretkey"

headers = {
    "Content-Type": "application/json",
    "X-Hasura-Admin-Secret": HASURA_ADMIN_SECRET
}

def make_request(payload):
    """Make request to Hasura"""
    response = requests.post(
        f"{HASURA_URL}/v1/metadata",
        json=payload,
        headers=headers,
        timeout=10
    )
    print(f"Status: {response.status_code}")
    if response.status_code >= 400:
        print(f"Error: {response.text}")
        return False
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return True

def track_tables():
    """Track company and product tables"""
    print("Tracking tables...")
    
    for table in ["company", "product", "Users"]:
        payload = {
            "type": "track_table",
            "args": {
                "schema": "public",
                "name": table
            }
        }
        print(f"\nTracking table: {table}")
        make_request(payload)
    
    time.sleep(2)

def create_role(role_name):
    """Create a role"""
    print(f"\nCreating role: {role_name}")
    # Roles are created implicitly when permissions are set

def setup_company_permissions():
    """Setup permissions for company table"""
    print("\n=== Setting up Company permissions ===\n")
    
    # Select permission for user role on company
    payload = {
        "type": "create_permission",
        "args": {
            "table": "company",
            "role": "user",
            "permission": {
                "select": {
                    "columns": ["id", "name", "created_at", "updated_at"],
                    "filter": {
                        "users": {
                            "id": {
                                "_eq": "X-Hasura-User-Id"
                            }
                        }
                    }
                }
            }
        }
    }
    print("Creating SELECT permission for company (user role)")
    make_request(payload)
    
    # Insert permission for user role on company
    payload = {
        "type": "create_permission",
        "args": {
            "table": "company",
            "role": "user",
            "permission": {
                "insert": {
                    "columns": ["name"],
                    "check": {
                        "users": {
                            "id": {
                                "_eq": "X-Hasura-User-Id"
                            }
                        }
                    }
                }
            }
        }
    }
    print("Creating INSERT permission for company (user role)")
    make_request(payload)

def setup_product_permissions():
    """Setup permissions for product table"""
    print("\n=== Setting up Product permissions ===\n")
    
    # Select permission for user role on product
    payload = {
        "type": "create_permission",
        "args": {
            "table": "product",
            "role": "user",
            "permission": {
                "select": {
                    "columns": ["id", "name", "comment", "quantity", "company_id", "created_at", "updated_at"],
                    "filter": {
                        "company": {
                            "users": {
                                "id": {
                                    "_eq": "X-Hasura-User-Id"
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    print("Creating SELECT permission for product (user role)")
    make_request(payload)
    
    # Insert permission for user role on product
    payload = {
        "type": "create_permission",
        "args": {
            "table": "product",
            "role": "user",
            "permission": {
                "insert": {
                    "columns": ["name", "comment", "quantity", "company_id"],
                    "check": {
                        "company": {
                            "users": {
                                "id": {
                                    "_eq": "X-Hasura-User-Id"
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    print("Creating INSERT permission for product (user role)")
    make_request(payload)

def main():
    """Main function"""
    try:
        track_tables()
        setup_company_permissions()
        setup_product_permissions()
        print("\n✅ Hasura configuration completed!")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
