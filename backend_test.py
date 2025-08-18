import requests
import sys
import json
from datetime import datetime

class BigGauapAPITester:
    def __init__(self, base_url="https://streetwear.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.created_product_id = None

    def run_test(self, name, method, endpoint, expected_status, data=None, headers=None):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}" if endpoint else self.api_url
        if headers is None:
            headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=10)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers, timeout=10)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers, timeout=10)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    if isinstance(response_data, list):
                        print(f"   Response: List with {len(response_data)} items")
                    elif isinstance(response_data, dict):
                        print(f"   Response keys: {list(response_data.keys())}")
                except:
                    print(f"   Response: {response.text[:100]}...")
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"   Response: {response.text[:200]}...")

            return success, response.json() if response.text and response.status_code < 500 else {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_root_endpoint(self):
        """Test the root API endpoint"""
        return self.run_test("Root API Endpoint", "GET", "", 200)

    def test_get_products(self):
        """Test getting all products"""
        success, response = self.run_test("Get All Products", "GET", "products", 200)
        if success and isinstance(response, list):
            print(f"   Found {len(response)} products")
            for product in response:
                print(f"   - {product.get('name', 'Unknown')} - ${product.get('price', 0)}")
        return success, response

    def test_init_products(self):
        """Test initializing default products"""
        return self.run_test("Initialize Products", "POST", "init-products", 200)

    def test_create_product(self):
        """Test creating a new product"""
        test_product = {
            "name": "Test Hoodie",
            "description": "A test hoodie for API testing",
            "price": 45.99,
            "image_url": "/images/test-hoodie.jpg",
            "category": "hoodies"
        }
        success, response = self.run_test("Create Product", "POST", "products", 200, test_product)
        if success and 'id' in response:
            self.created_product_id = response['id']
            print(f"   Created product with ID: {self.created_product_id}")
        return success, response

    def test_get_single_product(self, product_id):
        """Test getting a single product by ID"""
        if not product_id:
            print("❌ Skipping - No product ID available")
            return False, {}
        return self.run_test("Get Single Product", "GET", f"products/{product_id}", 200)

    def test_update_product(self, product_id):
        """Test updating a product"""
        if not product_id:
            print("❌ Skipping - No product ID available")
            return False, {}
        
        update_data = {
            "price": 49.99,
            "description": "Updated test hoodie description"
        }
        return self.run_test("Update Product", "PUT", f"products/{product_id}", 200, update_data)

    def test_delete_product(self, product_id):
        """Test deleting a product"""
        if not product_id:
            print("❌ Skipping - No product ID available")
            return False, {}
        return self.run_test("Delete Product", "DELETE", f"products/{product_id}", 200)

    def test_submit_contact(self):
        """Test submitting a contact form"""
        contact_data = {
            "name": "Test User",
            "email": "test@example.com",
            "message": "This is a test message from the API tester."
        }
        return self.run_test("Submit Contact Form", "POST", "contact", 200, contact_data)

    def test_get_contact_submissions(self):
        """Test getting contact submissions"""
        success, response = self.run_test("Get Contact Submissions", "GET", "contact", 200)
        if success and isinstance(response, list):
            print(f"   Found {len(response)} contact submissions")
        return success, response

    def test_legacy_endpoints(self):
        """Test legacy status endpoints"""
        print("\n📋 Testing Legacy Endpoints...")
        
        # Test status creation
        status_data = {"client_name": "API Tester"}
        success1, _ = self.run_test("Create Status Check", "POST", "status", 200, status_data)
        
        # Test getting status checks
        success2, response = self.run_test("Get Status Checks", "GET", "status", 200)
        if success2 and isinstance(response, list):
            print(f"   Found {len(response)} status checks")
        
        return success1 and success2

def main():
    print("🚀 Starting Big Gauap Empire API Tests")
    print("=" * 50)
    
    tester = BigGauapAPITester()
    
    # Test basic connectivity
    print("\n📡 Testing Basic Connectivity...")
    success, _ = tester.test_root_endpoint()
    if not success:
        print("❌ Cannot connect to API. Stopping tests.")
        return 1

    # Initialize products first
    print("\n🏪 Testing Product Management...")
    tester.test_init_products()
    
    # Test getting products
    success, products = tester.test_get_products()
    
    # Test CRUD operations on products
    tester.test_create_product()
    tester.test_get_single_product(tester.created_product_id)
    tester.test_update_product(tester.created_product_id)
    
    # Test contact form
    print("\n📧 Testing Contact Form...")
    tester.test_submit_contact()
    tester.test_get_contact_submissions()
    
    # Test legacy endpoints
    tester.test_legacy_endpoints()
    
    # Clean up - delete test product
    if tester.created_product_id:
        print("\n🧹 Cleaning up...")
        tester.test_delete_product(tester.created_product_id)

    # Print final results
    print("\n" + "=" * 50)
    print(f"📊 Final Results: {tester.tests_passed}/{tester.tests_run} tests passed")
    
    if tester.tests_passed == tester.tests_run:
        print("🎉 All tests passed!")
        return 0
    else:
        print(f"⚠️  {tester.tests_run - tester.tests_passed} tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())