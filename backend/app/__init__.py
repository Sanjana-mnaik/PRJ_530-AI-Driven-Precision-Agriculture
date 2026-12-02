import os
from flask import Flask
from backend.app.config.config import Config
from database.init_db import init_database
from backend.app.services.security_service import add_security_headers, generate_csrf_token

def create_app(config_class=Config):
    """
    Flask Application Factory.
    Initializes application, database, and registers all blueprints.
    """
    app = Flask(
        __name__,
        template_folder=os.path.join(Config.PROJECT_ROOT, "frontend", "templates"),
        static_folder=os.path.join(Config.PROJECT_ROOT, "frontend", "static")
    )
    
    app.config.from_object(config_class)
    
    # Ensure required directories exist
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(os.path.dirname(app.config["DATABASE_PATH"]), exist_ok=True)
    
    # Initialize database idempotently with tables, migrations, and seeds
    init_database(app.config["DATABASE_PATH"])
    
    # Register blueprints
    from backend.app.routes.main_routes import main_bp
    from backend.app.routes.api_routes import api_bp
    from backend.app.routes.auth_routes import auth_bp
    from backend.app.routes.admin_routes import admin_bp
    from backend.app.routes.blockchain_routes import blockchain_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(blockchain_bp)
    
    # Apply OWASP security headers
    app.after_request(add_security_headers)

    # Inject CSRF token into template context
    @app.context_processor
    def inject_csrf_token():
        return dict(csrf_token=generate_csrf_token())

    # Register template filters
    @app.template_filter("format_confidence")
    def format_confidence_filter(val):
        try:
            val_f = float(val)
            if val_f > 99.9:
                return ">99.9%"
            return f"{val_f:.2f}%"
        except (ValueError, TypeError):
            return f"{val}%"
    
    return app

