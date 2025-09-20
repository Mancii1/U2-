from flask_socketio import join_room, leave_room, send
from ..extensions import db
from ..models import Message

def init_chat_events(socketio):
    @socketio.on("join")
    def on_join(data):
        username = data.get("username", "Anonymous")
        room = data.get("room", "Network")  # room = problem category
        join_room(room)
        send({"system": True, "msg": f"{username} joined {room}"}, to=room)

    @socketio.on("leave")
    def on_leave(data):
        username = data.get("username", "Anonymous")
        room = data.get("room", "Network")
        leave_room(room)
        send({"system": True, "msg": f"{username} left {room}"}, to=room)

    @socketio.on("message")
    def on_message(data):
        username = data.get("username", "Anonymous")
        room = data.get("room", "Network")
        text = data.get("text", "")
        msg = Message(room=room, user=username, text=text)
        db.session.add(msg)
        db.session.commit()
        send({"user": username, "text": text}, to=room)
