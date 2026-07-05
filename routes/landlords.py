from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Landlord, Building, Units, Tenants, RentPayment, Issue
from app import db

landlords_bp = Blueprint('landlords', __name__)

@landlords_bp.route('/dashboard', methods=['GET'])
@jwt_required


#landlord dashboard
def dashboard():
     identity = get_jwt_identity()
     if identity['role'] != 'landlord':
          return jsonify ({'error':'you do not have permission'})
     
     Landlord = Landlord.query.get(identity['id'])
     Building = Building.query.filter_by(Landlord_id=Landlord.id).all()
     Tenant = Tenant.query.filter_by(Landlord_id=Landlord.id).all()
     open_issues = Issue.query.filter_by(Landlord_id=Landlord.id, status='open'),all()
     recent_payments = RentPayment.query.filter_by(Landlord_id=Landlord.id)\
     .order_by(RentPayment.created_at.desc()).limit(5).all


     Total_units = sum(len(b.units) for b in Building)

     return jsonify({
          'landlord' : Landlord.to_dict(),
          'stats' : {
               'total_buildings' : len(Building),
               'total_units' : Total_units,
               'total_tenants' : len(Tenants),
               'open_issues' : len(open_issues),
          },
          'buildings' : [b.to_dict() for b in Building],
          'recent_payments' : [p.to_dict() for p in RentPayment],
          'open_issues' : [i.to_dict() for i in open_issues],
     })


#creating  a building
@landlords_bp.route('/buildings', methods=['POST'])
@jwt_required
def create_caretaker():

     identity = get_jwt_identity()

     if identity ['role'] != 'Landord' :
          return jsonify({'error': 'you dont have permission'}), 403
     
     data = request.get_json()
     Landlord = Landlord.query.get(identity['id'])

     building = building (
          property_owner_id = 'Landlord.propert_owner_id',
          Landlord_id = Landlord.id,
          name = data['name'],
          address = data['address'],
     )

     db.session.add(building)
     db.session.commit()

     return jsonify (Building.to_dict()),201

#route to tenants
@landlords_bp.route('/dashboard', methods=['GET'])
@jwt_required
def dashboard():

     identity = get_jwt_identity()

     if identity['role'] != 'Landlord':
          return jsonify({'error': 'You do not have permissions'})
     
     data = request.get_jsonify()

     if Tenants.query.get.filter_by(email=data.get('email')).first():
          return jsonify({'error': 'That email is already registered'}), 409
     
     tenant = Tenants(
          unit_id = data['unit_id'],
          landlord_id = identity['id'],
          name = data['name'],
          email = data['email'],
          phone = data['phone']
     )
     tenant.set_password(data['password'])

#units
     unit = Units.query.get(data['unit_id'])
     if unit: 
          unit.status = 'occupied'

     db.session.add(tenant)
     db.session.commit()

     return jsonify(tenant.to_dict()), 201

#caretaker route
@landlords_bp.route('/caretakers', methods=['POST'])
@jwt_required
def create_caretaker():

     identity = get_jwt_identity()

     if identity['role'] != 'Landlord':
          return jsonify({'error': 'You dont have permission'}), 403
     
     data = request.get_jsnon()

     caretaker = caretaker(
          landlord_id = identity['id'],
          building_id = data['building_id'],
          name = data['name'],
          phone = data['phone']
     )

     db.seesion.add(caretaker)
     db.session.commit()

     return jsonify(caretaker.to_dict()), 201

#resolving issues
@landlords_bp.route('/issues/<int:issues_id>', methods=['PATCH'])
@jwt_required
def update_issues(issue_id):

     data = request.get_json()
     issue = Issue.query.get_or_404(issue_id)

     issue.status = data.get('status', issue.status)
     db.session.commit()

     return jsonify(issue.to_dict())

#lists of tenants
@landlords_bp.route('/Tenants', methods=['GET'])
@jwt_required
def get_all_tenants():

     identity = get_jwt_identity()

     if identity['role'] != 'landlord':
          return jsonify({'error': 'you do not have permissions'})
     
     tenants = Tenants.query.filter_by(Landlord_id=identity['id']).all()

     return jsonify({t.to_dict() for t in Tenants})










     

     