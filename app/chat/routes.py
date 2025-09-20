from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required, current_user

chat_bp = Blueprint('chat', __name__, template_folder='../templates')

@chat_bp.route('/')
def index():
    return render_template('index.html')

@chat_bp.route('/chat')
@login_required
def chat():
    return render_template('chat.html')

@chat_bp.route('/api/messages', methods=['GET'])
@login_required
def get_messages():
    # TODO: Implement message retrieval
    return jsonify([])