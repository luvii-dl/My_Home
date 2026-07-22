from werkzeug.security import generate_password_hash, check_password_hash 
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone                 
db = SQLAlchemy()

class PropertyOwners(db.Model):
    __tablename__ = 'property_owners'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)

    password_hash = db.Column(db.String(255), nullable=False)
    def set_password(self, password):
            self.password_hash = generate_password_hash(password)
    def check_password(self, password):
             return check_password_hash(self.password_hash, password) 
               

    landlords = db.relationship('Landlord', back_populates='property_owners', cascade='all, delete')
    buildings = db.relationship('Building', back_populates='property_owners', cascade='all, delete')

    def to_dict(self):
           return {
                  'id' : self.id,
                  'name' : self.name,
                  'email' : self.email,
                  'phone' : self.phone,
                  'role' : 'property_owner'
           }

class Landlord(db.Model):
        __tablename__='landlords'
        id = db.Column(db.Integer,primary_key=True)
        property_owners_id = db.Column(db.Integer, db.ForeignKey('property_owners.id'), nullable=True)
        name = db.Column(db.String(100), nullable=False)
        email= db.Column(db.String(100), unique=True, nullable=False)
        phone = db.Column(db.String(20), nullable=False)

        password_hash = db.Column(db.String(255), nullable=False)
        
        def set_password(self, password):
            self.password_hash = generate_password_hash(password)
        def check_password(self, password):
             return check_password_hash(self.password_hash, password)


        property_owners = db.relationship('PropertyOwners', back_populates='landlords')
        buildings = db.relationship('Building', back_populates='landlord', cascade='all, delete')
        caretakers = db.relationship('Caretaker', back_populates='landlord', cascade='all, delete')
        tenants = db.relationship('Tenants', back_populates='landlord', cascade='all, delete')
        payments = db.relationship('RentPayment', back_populates='landlord', cascade='all, delete')
        issue = db.relationship('Issue', back_populates='landlord', cascade='all, delete')

        def to_dict(self):
           return {
                  'id' : self.id,
                  'name' : self.name,
                  'email' : self.email,
                  'phone' : self.phone,
                  'role' : 'landlord',
                  'property_owners_id' : self.property_owners_id
           }


class Building(db.Model):
        __tablename__='buildings'
        id = db.Column(db.Integer, primary_key=True)
        property_owners_id = db.Column(db.Integer, db.ForeignKey('property_owners.id'), nullable=False)
        landlord_id = db.Column(db.Integer, db.ForeignKey('landlords.id'), nullable=False)
        name = db.Column(db.String(100), nullable=False)
        address = db.Column(db.String(225), nullable=False)
        created_at = db.Column(db.DateTime, default=datetime.now)

        property_owners = db.relationship('PropertyOwners', back_populates='buildings')
        landlord = db.relationship('Landlord', back_populates='buildings')                                  
        units = db.relationship('Units', back_populates='building', cascade='all, delete')
        issue = db.relationship('Issue', back_populates='buildings', cascade='all, delete')
        caretakers = db.relationship('Caretaker', back_populates='building')

        def to_dict(self):
              return {
                    'id' : self.id,
                    'property_owners_id' : self.property_owners_id,
                    'landlord_id' : self.landlord_id,
                    'name' : self.name,
                    'address' : self.address
              }


class Caretaker(db.Model):
        __tablename__='caretakers'
        id = db.Column(db.Integer, primary_key=True)
        landlord_id = db.Column(db.Integer, db.ForeignKey('landlords.id'), nullable=False)
        building_id = db.Column(db.Integer, db.ForeignKey('buildings.id'), nullable=False)
        name = db.Column(db.String(100), nullable=False)  
        phone = db.Column(db.String(20), nullable=False)

        landlord = db.relationship('Landlord', back_populates='caretakers')
        building = db.relationship('Building', back_populates='caretakers')


class Units(db.Model):
        __tablename__='units'
        id = db.Column(db.Integer, primary_key=True)
        building_id = db.Column(db.Integer, db.ForeignKey('buildings.id'), nullable=False)
        unit_number = db.Column(db.String(100), nullable=False)
        status = db.Column(db.String(50), nullable=False)

        building = db.relationship('Building', back_populates='units')
        tenants = db.relationship('Tenants', back_populates='units', cascade='all, delete')
        payments = db.relationship('RentPayment', back_populates='unit', cascade='all, delete')

        def to_dict(self):
              return {
                    'id' : self.id,
                    'buliding_id' : self.building_id,
                    'unit_number' : self.unit_number,
                    'status' : self.status
              }

class Tenants(db.Model):
        __tablename__='tenants'
        id = db.Column(db.Integer, primary_key=True)
        unit_id = db.Column(db.Integer, db.ForeignKey('units.id'), nullable=False)
        landlord_id = db.Column(db.Integer, db.ForeignKey('landlords.id'), nullable=False)
        name = db.Column(db.String(100), nullable=False)
        phone = db.Column(db.String(20), nullable=False, unique=True)
        email = db.Column(db.String(100), unique=True, nullable=False)
        created_at = db.Column(db.DateTime, default=datetime.now)

        password_hash = db.Column(db.String(255), nullable=False)
        def set_password(self, password):
            self.password_hash = generate_password_hash(password)
        def check_password(self, password):
            return check_password_hash(self.password_hash, password) 

        units = db.relationship('Units', back_populates='tenants')
        landlord = db.relationship('Landlord', back_populates='tenants')
        payments = db.relationship('RentPayment', back_populates='tenant', cascade='all, delete')
        issue = db.relationship('Issue', back_populates='tenant', cascade='all, delete')

        def to_dict(self):
           return {
                  'id' : self.id,
                  'name' : self.name,
                  'email' : self.email,
                  'phone' : self.phone,
                  'role' : 'tenant' 
           }

class RentPayment(db.Model):
        __tablename__='rent_payments'
        id = db.Column(db.Integer, primary_key=True)
        tenant_id = db.Column(db.Integer, db.ForeignKey('tenants.id'), nullable=False)
        unit_id = db.Column(db.Integer, db.ForeignKey('units.id'), nullable=False)
        landlord_id = db.Column(db.Integer,db.ForeignKey('landlords.id'), nullable=False)
        amount_paid = db.Column(db.Numeric(10, 2), nullable=False)
        payment_date = db.Column(db.DateTime, nullable=False)
        status = db.Column(db.String(50), nullable=False)
        receipt_number = db.Column(db.String(100), unique=True, nullable=False)
        created_at = db.Column(db.DateTime, default=datetime.now)

        tenant = db.relationship('Tenants', back_populates='payments')
        unit = db.relationship('Units', back_populates='payments')
        landlord = db.relationship('Landlord', back_populates='payments')

        def to_dict(self):
              return {
                    'id' : self.id,
                    'tenant_id': self.tenant_id,
                    'unit_id' : self.unit_id,
                    'landlord_id' : self.landlord_id,
                    'amount_paid' : self.amount_paid,
                    'payment_date' : self.payment_date,
                    'status' : self.status,
                    'receipt_number' : self.receipt_number
              }

class Issue(db.Model):
        __tablename__ = 'issue'
        id = db.Column(db.Integer, primary_key=True)
        tenant_id = db.Column(db.Integer, db.ForeignKey('tenants.id'), nullable=False)
        building_id = db .Column(db.Integer, db.ForeignKey('buildings.id'), nullable=False)
        landlord_id = db.Column(db.Integer, db.ForeignKey('landlords.id'), nullable=False)
        title = db.Column(db.String(255), nullable=False)
        description = db.Column(db.Text, nullable=False)
        status = db.Column(db.String(30), nullable=False, default='open')
        created_at = db.Column(db.DateTime, default=datetime.now)

        tenant = db.relationship('Tenants', back_populates='issue')
        buildings = db.relationship('Building', back_populates='issue')
        landlord = db.relationship('Landlord', back_populates='issue')

        def to_dict(self):
              return {
                    'id' : self.id,
                    'tenant_id' : self.tenant_id,
                    'building_id' : self.building_id,
                    'landlord_id' : self.landlord_id,
                    'title' : self.title,
                    'description' : self.description,
                    'status' : self.status
              }
        









    


