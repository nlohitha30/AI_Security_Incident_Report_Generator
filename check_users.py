from app import app
from models import User

with app.app_context():
    users = User.query.all()

    print("Registered Users:")

    for user in users:
        print(user.id, user.fullname, user.email, user.password)