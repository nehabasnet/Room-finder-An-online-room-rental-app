from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from accounts.models import User
from listings.models import Advertisement
from listings.models import Listing, ListingDocument, ListingFacility

ALL_DOCS = ['citizenship_front', 'citizenship_back', 'lalpurja', 'selfie']

HOUSE_RULES = (
    "No smoking inside the property.\n"
    "Quiet hours after 10 PM.\n"
    "Guests are welcome until 9 PM.\n"
    "Rent is due by the 5th of every month."
)
COORDS = {
    'Modern 2BHK Flat in Lazimpat': (27.7226, 85.3234),
    'Furnished Single Room near Patan Durbar': (27.6726, 85.3247),
    'Budget Room Near Tribhuvan University': (27.6811, 85.2886),
    'Luxury 3BHK Apartment in Pulchowk': (27.6806, 85.3166),
    'Hostel Accommodation in Thamel': (27.7154, 85.3123),
    'Family House in Pokhara Lakeside': (28.2096, 83.9590),
    '2-Room Set in Butwal City Center': (27.7003, 83.4488),
}

class Command(BaseCommand):
    help = 'Creates demo landlord/tenant users, listings and ad placements for local testing.'

    def handle(self, *args, **options):
        if Advertisement.objects.exists() or Listing.objects.exists():
            self.stdout.write(self.style.WARNING(
                'Demo data already exists — skipping. Delete existing Advertisement/Listing '
                'rows first if you want to reseed.'
            ))
            return

        demo_landlords = [
            ('Rajesh Sharma', 'rajesh@demo.com', '9841000010'),
            ('Sunita Maharjan', 'sunita@demo.com', '9841000011'),
            ('Bijay Thapa', 'bijay@demo.com', '9841000012'),
            ('Anil Gurung', 'anil@demo.com', '9841000013'),
            ('Priya Shrestha', 'priya@demo.com', '9841000014'),
            ('Mohan Adhikari', 'mohan@demo.com', '9841000015'),
            ('Kamala Poudel', 'kamala@demo.com', '9841000016'),
        ]
        owners = {}
        for full_name, email, phone in demo_landlords:
            first, _, last = full_name.partition(' ')
            user, _ = User.objects.get_or_create(email=email, defaults={
                'first_name': first, 'last_name': last, 'phone': phone,
                'role': 'landlord', 'is_active': True, 'email_verified': True,
            })
            user.set_password('DemoPass123')
            user.save()
            owners[full_name] = user

        listings_data = [
            {
                'title': 'Modern 2BHK Flat in Lazimpat', 'owner': 'Rajesh Sharma',
                'room_type': 'flat', 'location': 'Kathmandu', 'district': 'Kathmandu',
                'province': 'Bagmati', 'ward': '2', 'address': 'Lazimpat Marg',
                'price': 28000, 'deposit': 56000, 'bills': (False, False, True), 'days': 10,
                'status': 'approved', 'furnished': 'semi',
                'facilities': ['wifi', 'car_parking', 'bike_parking', 'attached_bathroom',
                               'kitchen', 'balcony', 'water_24_7', 'cctv'],
                'description': 'Bright two-bedroom flat on the third floor, a short walk from '
                               'the embassies and cafes of Lazimpat. Semi-furnished with a '
                               'modular kitchen, balcony and dedicated parking.',
                'docs': ALL_DOCS,
            },
            {
                'title': 'Furnished Single Room near Patan Durbar', 'owner': 'Sunita Maharjan',
                'room_type': 'single', 'location': 'Lalitpur', 'district': 'Lalitpur',
                'province': 'Bagmati', 'ward': '5', 'address': 'Mangal Bazar',
                'price': 9000, 'deposit': 9000, 'bills': (True, True, False), 'days': 3,
                'status': 'approved', 'furnished': 'furnished',
                'facilities': ['wifi', 'drinking_water', 'attached_bathroom', 'laundry'],
                'description': 'Cosy furnished room in a quiet lane near Patan Durbar Square. '
                               'Ideal for students and working professionals, with a bed, '
                               'desk, wardrobe and fast internet included.',
                'docs': ALL_DOCS,
            },
            {
                'title': 'Budget Room Near Tribhuvan University', 'owner': 'Bijay Thapa',
                'room_type': 'single', 'location': 'Kathmandu', 'district': 'Kathmandu',
                'province': 'Bagmati', 'ward': '14', 'address': 'Kirtipur',
                'price': 6500, 'deposit': 6500, 'bills': (False, False, False), 'days': 20,
                'status': 'pending', 'furnished': 'unfurnished',
                'facilities': ['kitchen', 'drinking_water'],
                'description': 'Budget-friendly room ideal for TU students. 5-minute walk from '
                               'campus. Common kitchen available. Safe and secure building with '
                               '24-hour gate access. Ideal for focused study with a quiet '
                               'environment.',
                'docs': ALL_DOCS, 'docs_status': 'pending',
            },
            {
                'title': 'Luxury 3BHK Apartment in Pulchowk', 'owner': 'Anil Gurung',
                'room_type': 'apartment', 'location': 'Lalitpur', 'district': 'Lalitpur',
                'province': 'Bagmati', 'ward': '3', 'address': 'Pulchowk Road',
                'price': 45000, 'deposit': 90000, 'bills': (True, False, True), 'days': 30,
                'status': 'approved', 'furnished': 'furnished',
                'facilities': ['wifi', 'car_parking', 'bike_parking', 'attached_bathroom',
                               'kitchen', 'balcony', 'water_24_7', 'cctv', 'security_guard',
                               'laundry'],
                'description': 'Spacious fully furnished three-bedroom apartment in a gated '
                               'building with a lift, 24-hour security and covered parking. '
                               'Close to the engineering campus and major bus routes.',
                'docs': ALL_DOCS,
            },
            {
                'title': 'Hostel Accommodation in Thamel', 'owner': 'Priya Shrestha',
                'room_type': 'hostel', 'location': 'Kathmandu', 'district': 'Kathmandu',
                'province': 'Bagmati', 'ward': '26', 'address': 'Thamel Marg',
                'price': 7000, 'deposit': 7000, 'bills': (True, True, True), 'days': 1,
                'status': 'approved', 'furnished': 'furnished',
                'facilities': ['wifi', 'drinking_water', 'laundry', 'cctv'],
                'description': 'Shared hostel accommodation in the vibrant tourist hub of '
                               'Thamel. Includes high-speed WiFi and locker storage, with '
                               'regular cleaning twice a week and a common rooftop area.',
                # Managed property: no Lalpurja on file, so only the owner badge shows.
                'docs': ['citizenship_front', 'citizenship_back', 'selfie'],
            },
            {
                'title': 'Family House in Pokhara Lakeside', 'owner': 'Mohan Adhikari',
                'room_type': 'house', 'location': 'Pokhara', 'district': 'Kaski',
                'province': 'Gandaki', 'ward': '6', 'address': 'Lakeside Road',
                'price': 32000, 'deposit': 64000, 'bills': (False, False, False), 'days': 15,
                'status': 'approved', 'furnished': 'unfurnished',
                'facilities': ['car_parking', 'bike_parking', 'attached_bathroom', 'kitchen',
                               'drinking_water', 'pet_allowed', 'balcony'],
                'description': 'Beautiful family house a few minutes from Phewa Lake, with a '
                               'garden, three bedrooms and mountain views from the terrace. '
                               'Pets are welcome.',
                'docs': ALL_DOCS,
            },
            {
                'title': '2-Room Set in Butwal City Center', 'owner': 'Kamala Poudel',
                'room_type': 'rooms', 'location': 'Butwal', 'district': 'Rupandehi',
                'province': 'Lumbini', 'ward': '8', 'address': 'Traffic Chowk',
                'price': 11000, 'deposit': 22000, 'bills': (True, False, False), 'days': 7,
                'status': 'approved', 'furnished': 'unfurnished',
                'facilities': ['kitchen', 'attached_bathroom', 'bike_parking', 'drinking_water'],
                'description': 'Well-maintained 2-room set with a separate kitchen and private '
                               'bathroom. Ideal for small families or couples, in a safe and '
                               'convenient part of Butwal close to the main market.',
                'docs': ALL_DOCS,
            },
        ]

        today = timezone.localdate()
        for d in listings_data:
            water, electricity, internet = d['bills']
            listing = Listing.objects.create(
                owner=owners[d['owner']], title=d['title'], room_type=d['room_type'],
                location=d['location'], district=d['district'], province=d['province'],
                ward_number=d['ward'], exact_address=d['address'],
                price=d['price'], security_deposit=d['deposit'],
                bills_water=water, bills_electricity=electricity, bills_internet=internet,
                available_from=today + timedelta(days=d['days']),
                house_rules=HOUSE_RULES, status=d['status'], description=d['description'],
                latitude=COORDS[d['title']][0], longitude=COORDS[d['title']][1],
            )
            ListingFacility.objects.create(
                listing=listing, furnished_status=d['furnished'],
                **{name: True for name in d['facilities']},
            )
            doc_status = d.get('docs_status', 'approved')
            for doc_type in d['docs']:
                ListingDocument.objects.create(listing=listing, doc_type=doc_type, status=doc_status)

        ads_data = [
            ('Homepage Top Banner', 'display_banner', '728x90', 18200),
            ('Between Listing Cards', 'banner', '336x280', 24100),
            ('Room Detail \u2014 Below Images', 'banner', '728x90', 12600),
            ('Phone Reveal (Rewarded)', 'rewarded', 'Full Screen', 69600),
        ]
        for title, ad_type, size, revenue in ads_data:
            Advertisement.objects.create(
                title=title, ad_type=ad_type, size=size, est_revenue=revenue, is_active=True,
            )

        self.stdout.write(self.style.SUCCESS(
            f'Seeded {len(demo_landlords)} landlords, {len(listings_data)} listings, '
            f'{len(ads_data)} ad placements.'
        ))