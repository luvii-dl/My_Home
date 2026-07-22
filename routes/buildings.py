from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from models import Building, Units, RentPayment, Issue, Tenants, db
import uuid
from datetime import datetime

buildings_bp = Blueprint('buildings', __name__)
units_bp     = Blueprint('units',     __name__)
payments_bp  = Blueprint('payments',  __name__)
issues_bp    = Blueprint('issues',    __name__)


# Get all buildings for the logged-in user
@buildings_bp.route('/', methods=['GET'])
@jwt_required()
def get_buildings():

    identity = get_jwt_identity()
    claims = get_jwt()

    if claims['role'] == 'property_owner':
        buildings = Building.query.filter_by(property_owners_id=int(identity)).all()

    elif claims['role'] == 'landlord':
        buildings = Building.query.filter_by(landlords_id=int(identity)).all()

    else:
        # Tenant only sees their own building
        tenant    = Tenants.query.get(int(identity))
        buildings = [tenant.unit.building] if tenant and tenant.unit else []

    return jsonify([b.to_dict() for b in buildings])


# Get all units inside a building
@buildings_bp.route('/<int:building_id>/units', methods=['GET'])
@jwt_required()
def get_units_in_building(building_id):

    units = Units.query.filter_by(buildings_id=building_id).all()

    return jsonify([u.to_dict() for u in units])

# Add a new unit to a building
@units_bp.route('/', methods=['POST'])
@jwt_required()
def create_unit():

    data = request.get_json()

    unit = Units(
        building_id = data['building_id'],
        unit_number = data['unit_number'],
        status      = data.get('status', 'vacant')
    )

    db.session.add(unit)
    db.session.commit()

    return jsonify(unit.to_dict()), 201


# Update a unit
@units_bp.route('/<int:unit_id>', methods=['PATCH'])
@jwt_required()
def update_unit(unit_id):

    unit = Units.query.get_or_404(unit_id)
    data = request.get_json()

    unit.status      = data.get('status',      unit.status)
    unit.unit_number = data.get('unit_number', unit.unit_number)

    db.session.commit()

    return jsonify(unit.to_dict())

# Record a rent payment
@payments_bp.route('/', methods=['POST'])
@jwt_required()
def record_payment():

    data = request.get_json()

    # Create a unique receipt number 
    receipt = 'RCP-' + uuid.uuid4().hex[:8].upper()

    payment = RentPayment(
        tenant_id      = data['tenant_id'],
        unit_id        = data['unit_id'],
        landlord_id    = data['landlord_id'],
        amount_paid    = data['amount_paid'],
        payment_date   = datetime.utcnow(),
        status         = data.get('status', 'paid'),
        receipt_number = receipt
    )

    db.session.add(payment)
    db.session.commit()

    return jsonify(payment.to_dict()), 201


# Get list of payments
@payments_bp.route('/', methods=['GET'])
@jwt_required()
def get_payments():

    identity = get_jwt_identity()
    claims = get_jwt()

    if claims['role'] == 'landlord':
        payments = RentPayment.query.filter_by(landlord_id=int(identity))\
                    .order_by(RentPayment.created_at.desc()).all()

    elif claims['role'] == 'tenant':
        payments = RentPayment.query.filter_by(tenant_id=int(identity))\
                    .order_by(RentPayment.created_at.desc()).all()

    else:
        payments = RentPayment.query.order_by(RentPayment.created_at.desc()).all()

    return jsonify([p.to_dict() for p in payments])

# Get all issues
@issues_bp.route('/', methods=['GET', 'POST'])
@jwt_required()
def get_issues():

    identity = get_jwt_identity()
    claims = get_jwt()

    if claims['role'] == 'tenant':
        issues = Issue.query.filter_by(tenant_id=int(identity))\
                    .order_by(Issue.created_at.desc()).all()

    elif claims['role'] == 'landlord':
        issues = Issue.query.filter_by(landlord_id=int(identity))\
                    .order_by(Issue.created_at.desc()).all()

    else:
        issues = Issue.query.order_by(Issue.created_at.desc()).all()

    return jsonify([i.to_dict() for i in issues])


# Update issue status
@issues_bp.route('/<int:issue_id>', methods=['PATCH'])
@jwt_required()
def update_issue(issue_id):

    issue = Issue.query.get_or_404(issue_id)
    data  = request.get_json()

    issue.status = data.get('status', issue.status)
    db.session.commit()

    return jsonify(issue.to_dict())