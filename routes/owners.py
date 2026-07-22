from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from models import PropertyOwners, Landlord, Building, db

owners_bp = Blueprint('owners', __name__)


@owners_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def dashboard():
   claims = get_jwt()
   if claims.get('role') not in ['property_owner', 'landlord']:
    return jsonify ({'error': 'Access denied'}), 403
   
   owner_id = get_jwt_identity()
   owner = PropertyOwners.query.get(int(owner_id))
   landlords = Landlord.query.filter_by(property_owners_id=owner.id).all()
   buildings = Building.query.filter_by(property_owners_id=owner.id).all()

   return jsonify({
        'owner': owner.to_dict(),
        'stats': {
            'total_landlords': len(landlords),
            'total_buildings': len(buildings),
            'total_units':     sum(len(b.units) for b in buildings),
            'total_tenants':   sum(len(u.tenants) for b in buildings for u in b.units),
        },
        'landlords': [l.to_dict() for l in landlords],
        'buildings':  [b.to_dict() for b in buildings],
    })


@owners_bp.route('/landlords', methods=['POST'])
@jwt_required()
def create_landlord():
    claims = get_jwt()
    identity = get_jwt_identity()
    if claims['role'] != 'property_owner':
        return jsonify({'error': 'Access denied'}), 403

    data = request.get_json()
    if Landlord.query.filter_by(email=int(identity)).first():
        return jsonify({'error': 'Email already registered'}), 409

    landlord = Landlord(
       
        name  = data['name'],
        email = data['email'],
        phone = data['phone']
    )
    landlord.set_password(data['password'])
    db.session.add(landlord)
    db.session.commit()
    return jsonify(landlord.to_dict()), 201
    