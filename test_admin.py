"""
Quick test to verify admin functionality
"""
import os
from config.settings import ADMIN_USERNAME
from database.db_manager import DatabaseManager
from auth.authentication import AuthManager

# Initialize
db = DatabaseManager()
auth = AuthManager(db)

admin_username = os.getenv("ADMIN_USERNAME", ADMIN_USERNAME or "admin")
admin_password = os.getenv("ADMIN_PASSWORD", "")
if not admin_password:
    os.environ["ADMIN_PASSWORD"] = "test_admin_password"
    admin_password = "test_admin_password"

# Test admin login with configured credentials
print("Testing admin login...")
success, message, user = auth.login_user(admin_username, admin_password)
assert success, f"Admin login failed: {message}"
assert user is not None and user.get("is_admin") is True

# Verify wrong password is rejected
bad_success, _, _ = auth.login_user(admin_username, "wrong_password")
assert not bad_success, "Admin login should reject wrong password"

print(f"Success: {success}")
print(f"Message: {message}")
print("User data:")
for key, value in user.items():
    print(f"  {key}: {value}")

print("\nChecking is_admin flag:")
print(f"  is_admin = {user.get('is_admin', False)}")

# Test getting all users
print("\n" + "=" * 50)
print("Testing database - getting all users...")
conn = db.get_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT id, username, email, created_at, is_active
    FROM users
    ORDER BY created_at DESC
""")
users = cursor.fetchall()

print(f"Found {len(users)} users:")
for u in users:
    user_dict = dict(u)
    print(f"  - {user_dict['username']} ({user_dict['email']}) - Active: {user_dict['is_active']}")

conn.close()

print("\n✅ All tests passed!")
