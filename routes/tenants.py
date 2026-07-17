from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Tenants, RentPayment, Issue

tenants_bp = Blueprint('Tenants', __name__)

#Tenats personal dashboard
@tenants_bp.route('/me', methods=['GET'])
@jwt_required()
def my_profile():

    identity = get_jwt_identity()

    if identity['role'] != 'tenant':
        return jsonify({'error': 'You do not have permission'}), 403
    
    tenant = Tenants.query.get(identity['id'])
    payments = RentPayment.query.filter_by(tenant_id=tenant.id).order_by(RentPayment.created_at.desc()).all
    issues = Issue.query.filter_by(tenant_id=tenant.id).order_by(Issue.created_at.desc()).all()

    return jsonify({
        'tenant' : tenant.to_dict(),
        'payments': [p.to_dict() for p in payments],
        'issues' : [i.to_dict() for i in issues],
    })

