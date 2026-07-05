from flask import Flask 
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from datetime import timedelta
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///My_Home.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY')
    
    db.init_app(app)
    JWTManager(app)

    from routes.auth import auth_bp
    from routes.owners import owners_bp
    from routes.landlords import landlords_bp
    from routes.tenants import tenants_bp
    from routes.buildings import buildings_bp
    from routes.units import units_bp
    from routes.payments import payments_bp
    from routes.issues import issues_bp

    app.register_blueprint(auth_bp,  url_prefix='/api/auth')
    app.register_blueprint(owners_bp, url_prefix='/api/owners')
    app.register_blueprint(landlords_bp, url_prefix='/api/landlords')
    app.register_blueprint(tenants_bp, url_prefixes='/api/tenants')
    app.register_blueprint(buildings_bp, url_prefixes='/api/buildings')
    app.register_blueprint(units_bp, url_prefixes='/api/units')
    app.register_blueprint(payments_bp, url_prefixes='/api/payments')
    app.register_blueprint(issues_bp, url_prefixes='/api/issues')

    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)



