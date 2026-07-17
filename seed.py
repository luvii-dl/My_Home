from app import create_app
from models import PropertyOwners, Landlord, Building, Units, Tenants, Caretaker, RentPayment, Issue, db
from datetime import datetime
import uuid

app = create_app()
with app.app_context():

    
    db.drop_all()
    db.create_all()

    print("Seeding database...")

    # 1. Property Owner
    owner = PropertyOwners(
        name  = "Jayden Moriasi",
        email = "jayden@gmail.com",
        phone = "0712000001"
    )
    owner.set_password("password123")
    db.session.add(owner)
    db.session.commit()

    # Landlord
    landlord = Landlord(
        property_owners_id = owner.id,
        name  = "Ian Chacha",
        email = "ian@gmail.com",
        phone = "0712000002"
    )
    landlord.set_password("password123")
    db.session.add(landlord)
    db.session.commit()

    # Buildings
    building1 = Building(
        property_owners_id = owner.id,
        landlord_id       = landlord.id,
        name    = "Sunset Apartments",
        address = "Ngong Road, Nairobi"
    )
    building2 = Building(
        property_owners_id = owner.id,
        landlord_id       = landlord.id,
        name    = "Kilimani Heights",
        address = "Kilimani, Nairobi"
    )
    db.session.add_all([building1, building2])
    db.session.commit()

    # Unit
    unit1 = Units(building_id=building1.id, unit_number="A1", status="occupied")
    unit2 = Units(building_id=building1.id, unit_number="A2", status="vacant")
    unit3 = Units(building_id=building2.id, unit_number="B1", status="occupied")
    unit4 = Units(building_id=building2.id, unit_number="B2", status="vacant")
    db.session.add_all([unit1, unit2, unit3, unit4])
    db.session.commit()

    # Caretaker
    caretaker = Caretaker(
        landlord_id = landlord.id,
        building_id = building1.id,
        name  = "Alvan Maina",
        phone = "0712000003"
    )
    db.session.add(caretaker)
    db.session.commit()

    # Tenants
    tenant1 = Tenants(
        unit_id     = unit1.id,
        landlord_id = landlord.id,
        name  = "Tiffany Ngoju",
        email = "alice@gmail.com",
        phone = "0712000004"
    )
    tenant1.set_password("password123")

    tenant2 = Tenants(
        unit_id     = unit3.id,
        landlord_id = landlord.id,
        name  = "Darrel langat",
        email = "darrel@gmail.com",
        phone = "0712000005"
    )
    tenant2.set_password("password123")

    db.session.add_all([tenant1, tenant2])
    db.session.commit()

    # Rent Payments
    payment1 = RentPayment(
        tenant_id      = tenant1.id,
        unit_id        = unit1.id,
        landlord_id    = landlord.id,
        amount_paid    = 15000,
        payment_date   = datetime.now(),
        status         = "paid",
        receipt_number = "RCP-" + uuid.uuid4().hex[:8].upper()
    )
    payment2 = RentPayment(
        tenant_id      = tenant2.id,
        unit_id        = unit3.id,
        landlord_id    = landlord.id,
        amount_paid    = 20000,
        payment_date   = datetime.now(),
        status         = "paid",
        receipt_number = "RCP-" + uuid.uuid4().hex[:8].upper()
    )
    db.session.add_all([payment1, payment2])
    db.session.commit()

    # Issue
    issue1 = Issue(
        tenant_id   = tenant1.id,
        building_id = building1.id,
        landlord_id = landlord.id,
        title       = "Broken window in bedroom",
        description = "The window latch is broken and won't close properly",
        status      = "open"
    )
    issue2 = Issue(
        tenant_id   = tenant2.id,
        building_id = building2.id,
        landlord_id = landlord.id,
        title       = "Water leak under the sink",
        description = "There is a slow drip from the pipe under the kitchen sink",
        status      = "resolved"
    )
    db.session.add_all([issue1, issue2])
    db.session.commit()

    print("Done! Here are your test login details:")
    print("─────────────────────────────────────────")
    print("Property Owner → jayden@gmail.com  / password123")
    print("Landlord       → ian@gmail.com  / password123")
    print("Tenant 1       → tiffany@gmail.com  / password123")
    print("Tenant 2       → darrel@gmail.com  / password123")
    print("─────────────────────────────────────────")