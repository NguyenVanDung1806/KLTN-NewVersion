# core/database_init.py
"""
Database initialization and management utilities
"""
from sqlalchemy import inspect
from ..database import engine, init_db, drop_db, SessionLocal
from ..models import User, Conversation, ChatHistory


def check_tables_exist():
    """Check if database tables exist"""
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    return {
        "users": "users" in tables,
        "conversations": "conversations" in tables,
        "chat_history": "chat_history" in tables
    }


def get_table_counts():
    """Get count of records in each table"""
    db = SessionLocal()
    try:
        return {
            "users": db.query(User).count(),
            "conversations": db.query(Conversation).count(),
            "chat_history": db.query(ChatHistory).count()
        }
    finally:
        db.close()


def create_test_user():
    """Create a test user for development"""
    from passlib.context import CryptContext
    
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    db = SessionLocal()
    
    try:
        # Check if test user already exists
        existing_user = db.query(User).filter(User.email == "test@nongtri.vn").first()
        if existing_user:
            print("⚠️  Test user already exists")
            return existing_user
        
        # Create test user
        test_user = User(
            email="test@nongtri.vn",
            username="testuser",
            hashed_password=pwd_context.hash("test123"),
            full_name="Test User",
            phone="0123456789",
            is_active=True,
            is_verified=True
        )
        
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        
        print(f"✅ Test user created: {test_user.email} / password: test123")
        return test_user
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error creating test user: {e}")
        return None
    finally:
        db.close()


def reset_database():
    """
    WARNING: Drop and recreate all tables.
    This will delete all data!
    """
    print("⚠️  Dropping all tables...")
    drop_db()
    print("✅ Creating new tables...")
    init_db()
    print("✅ Database reset complete")


def display_database_status():
    """Display current database status"""
    print("\n" + "="*60)
    print("📊 DATABASE STATUS")
    print("="*60)
    
    # Check tables
    tables = check_tables_exist()
    print("\n📋 Tables:")
    for table, exists in tables.items():
        status = "✅" if exists else "❌"
        print(f"  {status} {table}")
    
    # Get counts if tables exist
    if all(tables.values()):
        counts = get_table_counts()
        print("\n📈 Record Counts:")
        for table, count in counts.items():
            print(f"  {table}: {count}")
    
    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    # Initialize database
    init_db()
    
    # Display status
    display_database_status()
    
    # Create test user
    create_test_user()
    
    # Display status again
    display_database_status()
