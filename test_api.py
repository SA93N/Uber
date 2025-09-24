import requests

BASE_URL = "http://localhost:8000"

# Test registration
def test_register():
    data = {
        "email": "test@example.com",
        "password": "password123",
        "full_name": "Test User",
        "role": "employee"
    }
    response = requests.post(f"{BASE_URL}/auth/register", json=data)
    print(f"Register: {response.status_code}")
    if response.status_code == 200:
        print("Registration successful!")
    else:
        print(f"Error: {response.text}")

# Test login
def test_login():
    data = {
        "username": "test@example.com",
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=data)
    print(f"Login: {response.status_code}")
    if response.status_code == 200:
        token = response.json()["access_token"]
        print(f"Login successful! Token: {token[:20]}...")
        return token
    else:
        print(f"Error: {response.text}")
        return None

# Test admin registration and order creation
def test_admin():
    # Register admin
    admin_data = {
        "email": "admin@example.com",
        "password": "admin123",
        "full_name": "Admin User",
        "role": "admin"
    }
    response = requests.post(f"{BASE_URL}/auth/register", json=admin_data)
    print(f"Admin Register: {response.status_code}")
    if response.status_code == 200:
        print("Admin registered successfully!")
    elif response.status_code == 400:
        print("Admin already exists")

    # Login as admin
    login_data = {
        "username": "admin@example.com",
        "password": "admin123"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print(f"Admin Login: {response.status_code}")
    if response.status_code == 200:
        token = response.json()["access_token"]
        print("Admin login successful!")

        # Try to create order as admin
        order_data = {
            "pickup_location": "Moscow Admin",
            "delivery_location": "SPb Admin",
            "cargo_description": "Admin Test Cargo",
            "weight": 200.0,
            "volume": 5.0,
            "special_requirements": "Admin order"
        }
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(f"{BASE_URL}/orders/", json=order_data, headers=headers)
        print(f"Admin Create Order: {response.status_code}")
        if response.status_code == 200:
            print("Admin successfully created order!")
        else:
            print(f"Error creating order: {response.text}")
    else:
        print(f"Admin login failed: {response.text}")

# Test orders
def test_orders(token):
    headers = {"Authorization": f"Bearer {token}"}

    # Create order
    order_data = {
        "pickup_location": "Moscow",
        "delivery_location": "St. Petersburg",
        "cargo_description": "Electronics",
        "weight": 100.0,
        "volume": 2.0,
        "special_requirements": "Fragile"
    }
    response = requests.post(f"{BASE_URL}/orders/", json=order_data, headers=headers)
    print(f"Create Order: {response.status_code}")
    if response.status_code == 200:
        print("Order created successfully!")

    # Get orders
    response = requests.get(f"{BASE_URL}/orders/", headers=headers)
    print(f"Get Orders: {response.status_code}")
    orders = response.json()
    print(f"Orders count: {len(orders)}")

    # Get vehicles
    response = requests.get(f"{BASE_URL}/vehicles/", headers=headers)
    print(f"Get Vehicles: {response.status_code}")
    vehicles = response.json()
    print(f"Vehicles count: {len(vehicles)}")

if __name__ == "__main__":
    test_register()
    token = test_login()
    if token:
        test_orders(token)

    # Test admin functionality
    test_admin()