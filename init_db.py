from ext import app, db
from models import User, Post, Comment

with app.app_context():
    db.drop_all()
    db.create_all()

    admin_user = User(username_input = "Admin", password_input ="gethelpadmin?!", role="admin")
    admin_user.create()

