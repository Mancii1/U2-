from .extensions import db
from datetime import datetime

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    solved_issues = db.Column(db.Integer, default=0)  # Badge count

    def badge_level(self):
        # Simple badge system based on solved issues
        if self.solved_issues >= 10:
            return "Gold"
        elif self.solved_issues >= 5:
            return "Silver"
        elif self.solved_issues >= 1:
            return "Bronze"
        else:
            return "No Badge"

class Problem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    category = db.Column(db.String(80))  # "Network" / "Phone"
    text = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    solved = db.Column(db.Boolean, default=False)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    room = db.Column(db.String(120))  # Chat room name
    user = db.Column(db.String(80))
    text = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
