from flask import Flask, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from models import db
import os


def create_app():
    app = Flask(__name__, static_folder='static', static_url_path='')

    db_url = os.environ.get('DATABASE_URL', 'sqlite:///My_Home.db')
    if db_url.startswith('postgres://'):
        db_url = db_url.replace('postgres://', 'postgresql://', 1)
    app.config['SQLALCHEMY_DATABASE_URI'] = db_url
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.environ.get(
        'JWT_SECRET_KEY',
        'My_Home-super-secret-that-is-long-enough-key-123456789-done'
    )

    db.init_app(app)
    JWTManager(app)
    CORS(app, origins=["http://localhost:3000"])
    
    
    from routes.auth import auth_bp
    from routes.owners import owners_bp
    from routes.landlords import landlords_bp
    from routes.tenants import tenants_bp
    from routes.buildings import buildings_bp, units_bp, payments_bp, issues_bp
  
    app.register_blueprint(auth_bp,  url_prefix='/api/auth')
    app.register_blueprint(owners_bp, url_prefix='/api/owners')
    app.register_blueprint(landlords_bp, url_prefix='/api/landlords')
    app.register_blueprint(tenants_bp, url_prefix='/api/tenants')
    app.register_blueprint(buildings_bp, url_prefix='/api/buildings')
    app.register_blueprint(units_bp, url_prefix='/api/units')
    app.register_blueprint(payments_bp, url_prefix='/api/payments')
    app.register_blueprint(issues_bp, url_prefix='/api/issues')

    with app.app_context():
        from models import PropertyOwners, Tenants, Units, Issue, Caretaker, RentPayment
        db.create_all()

    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve_react(path):
        if path and os.path.exists(os.path.join(app.static_folder, path)):
            return send_from_directory(app.static_folder, path)
        return send_from_directory(app.static_folder, 'index.html')

    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)




