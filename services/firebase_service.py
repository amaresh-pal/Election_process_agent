import os

firebase_app = None

def init_firebase():
    """Initialize Firebase Admin SDK."""
    global firebase_app
    creds_path = os.environ.get('FIREBASE_CREDENTIALS', '')
    if not creds_path:
        print("Firebase credentials not configured. Using local storage.")
        return False
    try:
        import firebase_admin
        from firebase_admin import credentials
        cred = credentials.Certificate(creds_path)
        firebase_app = firebase_admin.initialize_app(cred)
        return True
    except Exception as e:
        print(f"Firebase init error: {e}")
        return False

def store_voter_record(voter_data):
    """Store voter record in Firestore (if Firebase is configured)."""
    if not firebase_app:
        return False
    try:
        from firebase_admin import firestore
        db = firestore.client()
        db.collection('voters').document(voter_data['epic']).set(voter_data)
        return True
    except Exception as e:
        print(f"Firestore error: {e}")
        return False
