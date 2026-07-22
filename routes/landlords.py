from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, create_access_token, get_jwt
from models import Landlord, Building, Units, Tenants, Caretaker, RentPayment, Issue, db

landlords_bp = Blueprint('landlords', __name__)


@landlords_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def dashboard():
    claims = get_jwt()
    if claims.get('role') not in ['landlord', 'property_owner']:
        return jsonify({'error':'access denied'}), 403
    
    landlord_id     = get_jwt_identity()
    landlord        = Landlord.query.get(int(landlord_id))
    buildings       = Building.query.filter_by(landlord_id=landlord.id).all()
    tenants         = Tenants.query.filter_by(landlord_id=landlord.id).all()
    open_issues     = Issue.query.filter_by(landlord_id=landlord.id, status='open').all()
    recent_payments = RentPayment.query.filter_by(landlord_id=landlord.id)\
                        .order_by(RentPayment.created_at.desc()).limit(5).all()

    return jsonify({
        'landlord': landlord.to_dict(),
        'stats': {
            'total_buildings': len(buildings),
            'total_units':     sum(len(b.units) for b in buildings),
            'total_tenants':   len(tenants),
            'open_issues':     len(open_issues),
        },
        'buildings':       [b.to_dict() for b in buildings],
        'recent_payments': [p.to_dict() for p in recent_payments],
        'open_issues':     [i.to_dict() for i in open_issues],
    })


@landlords_bp.route('/buildings', methods=['POST'])
@jwt_required()
def create_building():
    claims = get_jwt()
    if claims['role'] not in ['landlord', 'property_owner']:
        return jsonify({'error': 'Access denied'}), 403
    
    landlord_id = get_jwt_identity()
    data     = request.get_json()
    landlord = Landlord.query.get(int(landlord_id))

    building = Building(

        landlord_id       = landlord.id,
        name    = data['name'],
        address = data['address']
    )
    db.session.add(building)
    db.session.commit()
    return jsonify(building.to_dict()), 201


@landlords_bp.route('/tenants', methods=['POST'])
@jwt_required()
def create_tenant():
    claims = get_jwt()
    if claims['role'] not in ['landlord', 'property_owner']:
        return jsonify({'error': 'Access denied'}), 403
    
    landlord_id = get_jwt_identity()
    data = request.get_json()
    if Tenants.query.filter_by(email=data.get('email')).first():
        return jsonify({'error': 'Email already registered'}), 409

    tenant = Tenants(
        unit_id     = data['unit_id'],
        landlord_id = int(landlord_id),
        name        = data['name'],
        email       = data['email'],
        phone       = data['phone']
    )
    tenant.set_password(data['password'])

    unit = Units.query.get(data['unit_id'])
    if unit:
        unit.status = 'occupied'

    db.session.add(tenant)
    db.session.commit()
    return jsonify(tenant.to_dict()), 201


@landlords_bp.route('/caretakers', methods=['POST'])
@jwt_required()
def create_caretaker():
    claims = get_jwt_identity()
    if claims['role'] not in ['landlord', 'property_owner']:
        return jsonify({'error': 'Access denied'}), 403
    
    landlord_id = get_jwt_identity()
    data      = request.get_json()
    caretaker = Caretaker(
        landlord_id = int(landlord_id),
        building_id = data['building_id'],
        name        = data['name'],
        phone       = data['phone']
    )
    db.session.add(caretaker)
    db.session.commit()
    return jsonify(caretaker.to_dict()), 201


@landlords_bp.route('/issues', methods=['GET'])
@jwt_required()
def get_issues():
    claims = get_jwt()
    if claims['role'] not in ['landlord', 'property_owner']:
        return jsonify({'error': 'Access denied'}), 403
   
    landlord_id = get_jwt_identity()
    issues = Issue.query.filter_by(landlord_id=int(landlord_id))\
                .order_by(Issue.created_at.desc()).all()
    return jsonify([i.to_dict() for i in issues])


@landlords_bp.route('/issues/<int:issue_id>', methods=['PATCH'])
@jwt_required()
def update_issue(issue_id):
    claims = get_jwt()
    if claims['role'] not in ['landlord', 'property_owner']:
        return jsonify({'error': 'Access denied'}), 403

    data  = request.get_json()
    issue = Issue.query.get_or_404(issue_id)
    issue.status = data.get('status', issue.status)
    db.session.commit()
    return jsonify(issue.to_dict())