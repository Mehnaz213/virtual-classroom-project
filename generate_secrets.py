#!/usr/bin/env python3
"""
Generate Secure Secrets for Focus Mate Deployment

Usage:
    python generate_secrets.py

This script generates cryptographically secure random strings
for use in production environment variables.
"""

import secrets
import string


def generate_secret_key(length=64):
    """Generate a secure random secret key."""
    return secrets.token_urlsafe(length)


def generate_password(length=32):
    """Generate a secure random password with mixed characters."""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def generate_database_password(length=32):
    """Generate a database-safe password (no special chars that might conflict)."""
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def main():
    print("=" * 70)
    print("Focus Mate - Secure Secrets Generator")
    print("=" * 70)
    print()
    
    print("🔐 APP_SECRET_KEY (for JWT token signing)")
    print("-" * 70)
    secret_key = generate_secret_key(64)
    print(f"APP_SECRET_KEY={secret_key}")
    print()
    print("✅ Copy this to Render environment variables")
    print()
    
    print("=" * 70)
    print("🔒 Database Password (PostgreSQL)")
    print("-" * 70)
    db_password = generate_database_password(32)
    print(f"POSTGRES_PASSWORD={db_password}")
    print()
    print("✅ Use this if creating your own PostgreSQL instance")
    print("   (Render auto-generates this for their hosted DB)")
    print()
    
    print("=" * 70)
    print("👤 Admin Account Password")
    print("-" * 70)
    admin_password = generate_password(20)
    print(f"Admin Password: {admin_password}")
    print()
    print("✅ Use this when creating admin account in Render Shell")
    print("   Save this in a secure password manager!")
    print()
    
    print("=" * 70)
    print("📝 Summary")
    print("=" * 70)
    print()
    print("Generated secure secrets for your production deployment:")
    print()
    print("1. APP_SECRET_KEY (64 chars) - for Render environment variables")
    print("2. Database password (32 chars) - if creating custom PostgreSQL")
    print("3. Admin password (20 chars) - for admin account creation")
    print()
    print("⚠️  IMPORTANT:")
    print("   - Never commit these secrets to Git")
    print("   - Save in a secure password manager")
    print("   - Use different values for dev and production")
    print()
    print("=" * 70)
    print("🔄 Need new secrets? Just run this script again!")
    print("=" * 70)


if __name__ == "__main__":
    main()
