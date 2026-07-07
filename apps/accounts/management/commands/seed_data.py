import random
from datetime import datetime, timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth.hashers import make_password

from apps.accounts.models import User
from apps.departments.models import Department
from apps.production.models import ProductionRecord
from apps.inventory.models import InventoryRecord
from apps.auditlogs.models import AuditLog


class Command(BaseCommand):
    help = 'Seed the database with sample data for development'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')

        departments = [
            {'name': 'Assembly', 'description': 'Product assembly and final integration'},
            {'name': 'Machining', 'description': 'CNC machining and precision parts'},
            {'name': 'Packaging', 'description': 'Product packaging and labeling'},
            {'name': 'Quality Control', 'description': 'Quality assurance and testing'},
            {'name': 'Warehouse', 'description': 'Storage and logistics management'},
        ]
        dept_objs = []
        for dept_data in departments:
            dept, _ = Department.objects.get_or_create(
                name=dept_data['name'],
                defaults=dept_data
            )
            dept_objs.append(dept)
        self.stdout.write(f'Created {len(dept_objs)} departments')

        admin, _ = User.objects.get_or_create(
            email='admin@dss.com',
            defaults={
                'username': 'admin',
                'first_name': 'System',
                'last_name': 'Admin',
                'role': User.Role.ADMIN,
                'password': make_password('Admin@123'),
                'is_staff': True,
                'is_superuser': True,
            }
        )
        self.stdout.write('Created admin user')

        managers_data = [
            {'email': 'manager1@dss.com', 'username': 'manager1', 'first_name': 'John', 'last_name': 'Doe'},
            {'email': 'manager2@dss.com', 'username': 'manager2', 'first_name': 'Jane', 'last_name': 'Smith'},
            {'email': 'manager3@dss.com', 'username': 'manager3', 'first_name': 'Bob', 'last_name': 'Johnson'},
        ]
        for i, mgr_data in enumerate(managers_data):
            User.objects.get_or_create(
                email=mgr_data['email'],
                defaults={
                    'username': mgr_data['username'],
                    'first_name': mgr_data['first_name'],
                    'last_name': mgr_data['last_name'],
                    'role': User.Role.MANAGER,
                    'department': dept_objs[i],
                    'password': make_password('Manager@123'),
                }
            )
        self.stdout.write('Created 3 managers')

        staff_data = [
            {'email': 'staff1@dss.com', 'username': 'staff1', 'first_name': 'Alice', 'last_name': 'Brown'},
            {'email': 'staff2@dss.com', 'username': 'staff2', 'first_name': 'Charlie', 'last_name': 'Davis'},
            {'email': 'staff3@dss.com', 'username': 'staff3', 'first_name': 'Diana', 'last_name': 'Evans'},
            {'email': 'staff4@dss.com', 'username': 'staff4', 'first_name': 'Frank', 'last_name': 'Garcia'},
            {'email': 'staff5@dss.com', 'username': 'staff5', 'first_name': 'Grace', 'last_name': 'Harris'},
        ]
        for i, stf_data in enumerate(staff_data):
            User.objects.get_or_create(
                email=stf_data['email'],
                defaults={
                    'username': stf_data['username'],
                    'first_name': stf_data['first_name'],
                    'last_name': stf_data['last_name'],
                    'role': User.Role.STAFF,
                    'department': dept_objs[i % len(dept_objs)],
                    'password': make_password('Staff@123'),
                }
            )
        self.stdout.write('Created 5 staff users')

        products = [
            'Engine Block A200', 'Transmission Gear T100', 'Hydraulic Pump H50',
            'Control Panel CP300', 'Steering Assembly S150', 'Brake System B75',
            'Cooling Unit CU400', 'Electrical Harness EH250', 'Suspension Spring SS180',
            'Fuel Injector FI90', 'Radiator Assembly RA350', 'Alternator AL120',
            'Starter Motor SM80', 'Clutch Disk CD200', 'Drive Shaft DS160',
        ]
        staff_users = User.objects.filter(role=User.Role.STAFF)
        today = timezone.now().date()
        ProductionRecord.objects.all().delete()

        production_records = []
        for dept in dept_objs:
            for day_offset in range(90):
                prod_date = today - timedelta(days=day_offset)
                product = random.choice(products)
                planned = random.randint(80, 200)
                efficiency = random.uniform(0.70, 1.05)
                actual = int(planned * efficiency)
                cost = round(random.uniform(500, 5000), 2)
                production_records.append(ProductionRecord(
                    product_name=f'{product} ({dept.name})',
                    production_date=prod_date,
                    planned_quantity=planned,
                    actual_quantity=actual,
                    production_cost=cost,
                    department=dept,
                    created_by=random.choice(staff_users),
                ))
        ProductionRecord.objects.bulk_create(production_records)
        self.stdout.write(f'Created {len(production_records)} production records')

        inventory_categories = ['Raw Material', 'Work in Progress', 'Finished Goods', 'Supplies', 'Spare Parts']
        inventory_items = [
            'Steel Sheet 2mm', 'Aluminum Billet', 'Copper Wire 12AWG', 'Rubber Seal',
            'Ball Bearing 6205', 'Hydraulic Fluid 5L', 'LED Indicator', 'Fastener M8',
            'Spring Washer', 'O-Ring Kit', 'Circuit Board PCB', 'Sensor Module',
            'Pressure Gauge', 'Temperature Controller', 'PVC Tubing',
            'Packaging Box', 'Label Roll', 'Adhesive Tape', 'Safety Gloves',
            'Machine Oil 20L', 'Filter Element', 'Belt Drive', 'Gear Set',
            'Electrical Fuse', 'Relay Switch', 'Pneumatic Cylinder', 'Valve Assembly',
            'Coolant 10L', 'Welding Rod', 'Grinding Wheel',
        ]
        InventoryRecord.objects.all().delete()

        inventory_records = []
        for item_name in inventory_items:
            category = random.choice(inventory_categories)
            qty = random.randint(0, 500)
            reorder = random.randint(10, 100)
            cost = round(random.uniform(5, 500), 2)
            inventory_records.append(InventoryRecord(
                item_name=item_name,
                category=category,
                quantity_in_stock=qty,
                reorder_level=reorder,
                unit_cost=cost,
            ))
        InventoryRecord.objects.bulk_create(inventory_records)
        self.stdout.write(f'Created {len(inventory_records)} inventory records')

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
        self.stdout.write('')
        self.stdout.write('Login Credentials:')
        self.stdout.write('  Admin:   admin@dss.com / Admin@123')
        self.stdout.write('  Manager: manager1@dss.com / Manager@123')
        self.stdout.write('  Staff:   staff1@dss.com / Staff@123')
