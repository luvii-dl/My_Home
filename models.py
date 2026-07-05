from flask_sqlalchemy import SQLAlchemy
import datetime
db = SQLAlchemy()

class PropertyOwners(db.Model):
    __tablename__ = 'property_owners'
    id = db.Column(db.Integer, pk=True, increment=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    phone = db.Column(db.Interger, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    landlords = db.relationship('Landlord', back_populates='propert_owner', cascade='all, delete')

class Landlord(db.Model):
        __tablename__='landlords'
        id = db.Column(db.Integer,pk=True)
        property_owner_id = db.Column(db.Integer, db.ForeignKey('property_owners.id'), nullable=False)
        name = db.Column(db.String(100), nullable=False)
        email= db.Column(db.String(100), unique=True, nullable=False)
        phone = db.Column(db.Integer(20), nullable=False)

        property_owner_id = db.relationship('PropertOwner', back_populates='landlords')
        buildings = db.relationship('Building', back_populates='landlord', cascade='all, delete')
        caretakers = db.relationship('Caretaker', back_populates='landlord', cascade='all, delete')
        tenants = db.relationship('Tenant', back_populates='landlord', cascade='all, delete')
        payments = db.relationship('RentPayment', back_populates='landord', cascade='all, delete')
        issues = db.relationship('Issues', back_populates='landlord', cascade='all, delete')


class Building(db.Models):
        __tablename__='buildings'
        id = db.Column(db.integer, pk=True)
        propert_owner_id = db.Column(db.integer, db.ForeignKey('property_owners.id'), nullable=False)
        landlord_id = db.Column(db.Integer, db.ForeignKey('landlords.id'), nullable=False)
        name = db.Column(db.String(100), nullable=False)
        address = db.column(db.String(225), nullable=False)
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        property_owner = db.relationship('PropertOwner', back_populates='buildings')
        landlord = db.relationship('Landlord', back_populates='buildings')
        units = db.relationship('Unit', back_populates='buildings', cascade='all, delete')
        issues = db.relationship('Unit', back_populates='buildings', cascade='all, delete')


class Caretaker(db.Models):
        __tablename__='care_takers'
        id = db.Column(db.Integer, pk=True)
        landlord_id = db.Column(db.Integer, db.ForeignKey('landlord_id'), nullable=False)
        building_id = db.Column(db.Integer, db.ForeignKey('building_id'), nullable=False)
        name = db.Column(db.String(100), nullable=False)
        phone = db.Column(db.Integer, nullable=False)

        landlord = db.relationship('Landlord', back_populates='care_takers')
        building = db.relationship('Building', back_populates='care_takers')


class Units(db.Models):
        __tablename__='units'
        id = db.Column(db.Integer, pk=True)
        building_id = db.Column(db.Integer, db.ForeignKey('buildings.id'), nullable=False)
        unit_number = db.Column(db.String(100), nullable=False)
        status = db.Column(db.String(50), nullable=False)

        building = db.relationship('Building', back_populates='units')
        tenants = db.relationships('Tenants', back_populates='units', cascade='all, delete')
        payments = db.relationship('RentPayment', back_populates='unit', cascade='all, delete')

class Tenants(db.Models):
        __tablename__='tenants'
        id = db.Column(db.Integer, pk=True)
        unit_id = db.Column(db.Integer, db.ForeignKey('units.id'), nullable=False)
        landlord_id = db.Column(db.Integer, db.ForeignKey('landlords.id'), nullable=False)
        name = db.Column(db.String(100), nullable=False)
        email = db.Column(db.String(100), unique=True, nullable=False)
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        unit = db.relationship('Unit', back_populates='tenants')
        landlord = db.relationship('Landlord', back_populates='tenants')
        payments = db.relationship('RentPayment', back_populates='tenant', cascade='all, deletes')
        issues = db.relationship('Issue', back_populates='tenants', cascade='all, delete')

class RentPayment(db.Models):
        __tablename__='rent_payments'
        id = db.Column(db.Integer, pk=True)
        tenant_id = db.Column(db.Integer, db.ForeignKey('tenants.id'), nullable=False)
        unit_id = db.Column(db.Integer, db.ForeignKey('units.id'), nullable=False)
        landlord_id = db.Column(db.Integer,db.ForeignKey('landlord.id'), nullable=False)
        amount_paid = db.Column(db.Numeric(10, 2), nullable=False)
        payment_date = db.Column(db.DateTime, nullable=False)
        status = db.Column(db.String(50), nullable=False)
        receipt_number = db.Column(db.String(100), unique=True, nullable=False)
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        tenant = db.relationship('Tenant', back_populates='payments')
        unit = db.relationship('Unit', back_populates='payments')
        landlord = db.relationship('Landlord', back_populates='payments')

class Issue(db.Models):
        __tablename__ = 'issue'
        id = db.Column(db.Integer, primary_key=True)
        tenant_id = db.Column(db.Integer, db.ForeignKey('tenants_id'), nullable=False)
        building_id = db .Column(db.Integer, db.ForeignKey('building_id'), nullable=False)
        landlord_id = db.Column(db.Integer, db.ForeignKey('landlord_id'), nullable=False)
        title = db.Column(db.String(255), nullable=False)
        description = db.Column(db.Text, nullable=False)
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        tenant = db.relationship('Tenant', back_populates='issues')
        building = db.relationship('Building', back_populates='issues')
        landlord = db.relationship('Landlord', back_populates='issues')
        









    


