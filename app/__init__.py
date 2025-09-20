from flask import Flask
from .extensions import db, migrate, cors, socketio
from .auth.routes import auth_bp
from .problems.routes import problems_bp
from .chat.routes import chat_bp
from .chat.events import init_chat_events
import os

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    
    # Ensure instance folder exists with proper permissions
    instance_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'instance'))
    try:
        os.makedirs(instance_path, mode=0o777, exist_ok=True)
    except OSError as e:
        print(f"Warning: Could not create instance directory: {e}")

    # Configure absolute database path
    db_path = os.path.join(instance_path, 'u2.sqlite')
    
    app.config.from_mapping(
        SECRET_KEY="devkey",
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{db_path}",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SQLALCHEMY_ENGINE_OPTIONS={
            'connect_args': {'check_same_thread': False}
        }
    )

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)
    socketio.init_app(app, cors_allowed_origins="*")

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(problems_bp, url_prefix="/problems")
    app.register_blueprint(chat_bp, url_prefix="/")
    init_chat_events(socketio)

    # Create DB tables within app context
    with app.app_context():
        try:
            db.create_all()
            print(f"Database initialized at: {db_path}")
        except Exception as e:
            print(f"Error creating database: {e}")

    return app
