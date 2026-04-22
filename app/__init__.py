from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from config.config import config

db = SQLAlchemy()

def create_app(config_name='development'):
    """Application Factory"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    
    # Root route
    @app.route('/')
    def home():
        return jsonify({
            "message": "Welcome to Flask CRUD API",
            "version": "1.0.0",
            "endpoints": {
                "create_item": "POST /api/items",
                "get_all_items": "GET /api/items",
                "get_single_item": "GET /api/items/<id>",
                "update_item": "PUT /api/items/<id>",
                "delete_item": "DELETE /api/items/<id>"
            }
        })
    
    # Health check route
    @app.route('/health')
    def health():
        return jsonify({"status": "API is running"}), 200
    
    # Register blueprints
    from app.routes.items import items_bp
    app.register_blueprint(items_bp)
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    return app
