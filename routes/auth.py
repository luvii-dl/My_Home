from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from models import PropertyOwners, Landlord, Tenants
from app import db

auth_bp = Blueprint('auth', __name__)

#login for the roles
auth_bp.route('/login', methods=['POST'])
def login():

    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password :
        return jsonify ({'error': 'please enter email and password'}), 400
     
    user = PropertyOwners.query.filter_by(email=email).first()
    if user and user.check_password(password):
        token = create_access_token(identity={'id':user.id, 'role':'propert_owner'})
        return jsonify({'token': token, 'user':user.to_dict()})

    user = Landlord.query.filter_by(email=email).first()
    if user and user.check_password(password): 
        token = create_access_token(identity={'id':user.id, 'role':'landlord'})
        return jsonify ({'token':token, 'user': user.to_dict()})
    
    user = Tenants.query.filter_by(email=email).first()
    if user and user.check_password(password):
        token = create_access_token(identity={'id':user.id, 'role':'tenant'})
        return jsonify({'token': token, 'user': user.to_dict})
    
    return jsonify({'error': 'wrong email or password'}), 401

#registering a new property owner
@auth_bp.route('/register', methods=['POST'])
def register():
     
     data = request.get_json()

     existing = PropertyOwners.query.filter_by(email=data.get('email')).first()
     if existing:
         return jsonify({'error': 'Email is already registered'}), 409
     
     owner = PropertyOwners(
         name = data['name'],
         email = data['email'],
         phone = data['phone']
     )
     owner.set_password(data['password'])

     db.session.add(owner)
     db.session.commit()

     token = create_access_token(identity={'id': owner.id, 'role':'propert_owner'})
     return jsonify({'token':token, 'user':owner.to_dict()}), 201




    





