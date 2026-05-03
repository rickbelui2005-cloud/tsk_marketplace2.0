from flask import Flask
from config import Config
from models import db
from flask_login import LoginManager

def create_app():
    """
    Initialise the core application with premium configurations.
    """
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize Database
    db.init_app(app)

    # Initialise Session Management
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'  # Redirects to login if unauthorised
    login_manager.init_app(app)

    from models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register Blueprints for modular routing
    from routes.auth import auth_bp
    from routes.tasks import task_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        # Ensure tables are created before the first request
        db.create_all()
    
    # Running the dashboard on local development server
    app.run(debug=True)