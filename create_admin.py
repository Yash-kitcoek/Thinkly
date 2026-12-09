"""
Create admin user directly in database
"""
import os
import sys
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from config.settings import ADMIN_USERNAME
from database.db_manager import DatabaseManager
from auth.authentication import AuthManager


def create_admin_user():
    """Create admin user using ADMIN_USERNAME and ADMIN_PASSWORD from environment."""
    print("Creating admin user...")

    admin_username = os.getenv("ADMIN_USERNAME", ADMIN_USERNAME or "admin")
    admin_password = os.getenv("ADMIN_PASSWORD", "")

    if not admin_password:
        print("❌ ADMIN_PASSWORD is not set in environment or .env file.")
        sys.exit(1)

    db = DatabaseManager()
    auth = AuthManager(db)

    # Check if admin user already exists
    existing_user = db.get_user_by_username(admin_username)

    if existing_user:
        print("✅ Admin user already exists!")
        print(f"   Username: {admin_username}")
        print("   You can login with your configured password")
        return

    # Create admin user
    success, message = auth.register_user(
        username=admin_username,
        email="admin@thinkly.local",
        password=admin_password
    )

    if success:
        print("✅ Admin user created successfully!")
        print(f"   Username: {admin_username}")
        print("   Email: admin@thinkly.local")
        print("\nYou can now login at: http://localhost:8501")
    else:
        print(f"❌ Failed to create admin user: {message}")


if __name__ == "__main__":
    create_admin_user()
