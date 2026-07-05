from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import PropertyOwners, Landlord, Building
from app import db

owners_bp = Blueprint('owners', __name__)

@owners_bp.route('/dashboard', methods=['GET'])
@jwt_required
def dashboard():
    identity =  get_jwt_identity()

    if identity['role'] != 'property_owner':
        return jsonify({'error': 'You do not have permissions'}), 403
    
    owner = PropertyOwners.query.get(identity['id'])
    Landlord = Landlord.query.filter_by(property_owner_id=owner.id).all()
    Building = Building.query.filter_by(property_owner_id=owner.id).all()

    total_units = sum(len(b.units) for b in Building)
    total_tenants = sum(len(u.tenants) for b in Building for u in b.units)

    return jsonify({
        'owner': owner.to_dict(),
        'stats' : {
            'total_landlords': len(Landlord),
            'total_buildings': len(Building),
            'total_units' : total_units,
            'total_tenants' : total_tenants,
        },
        'Landlord' : [l.todict() for l in Landlord],
        'Building' : [b.to_dict() for b in Building],
    })

@owners_bp.route('/landlords', methods=['POST'])
@jwt_required
def create_landlord():

    identity = get_jwt_identity()

    if identity['role'] != 'property_owner':
        return jsonify ({'error': 'You do not have permission'}), 403
    
    data = request.get_json()

    if Landlord.query.get.filter_by(email=data.get('email')).first():
        return jsonify({'error': 'The email is already registered'})
    
    landlord = Landlord(
        property_owner_id = identity['id'],
        name = data['name'],
        email = data['email'],
        phone = data['phone']
    )
    landlord.set_password(data['password'])

    db.session.add(landlord)
    db.session.commit()

    return jsonify(landlord.to_dict()), 201

@owners_bp.route('/landlords', methods=['GET'])
@jwt_required
def get_landlords():
    identity = get_jwt_identity()
    landlords = Landlord.query.filter_by(property_owner_id=identity)

    return jsonify([l.to_dict()for l in Landlord])




    


    
    