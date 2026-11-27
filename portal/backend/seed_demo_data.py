import os
import django
from datetime import date, time

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'freshverse.settings')
django.setup()

from django.contrib.auth import get_user_model
from core.models import Hostel, BusRoute, CampusInfo, AcademicCalendar, Club
from academic.models import Faculty, StudentProfile, Timetable
from events.models import Announcement

User = get_user_model()


def seed_all():
    print("Seeding FreshVerse NeonDB database...")

    # 1. Seed Transport (24 Bus Routes)
    routes_data = [
        {"route_no": "1", "source": "Devi Theatre", "destination": "Main Campus", "blocks_served": "RV Block, KS Block", "timings_json": [{"stop": "Vee Stop", "time": "07:30 AM"}, {"stop": "Renga", "time": "07:45 AM"}, {"stop": "Kovil", "time": "08:00 AM"}, {"stop": "Devi", "time": "08:15 AM"}]},
        {"route_no": "2", "source": "Teppakulam", "destination": "Main Campus", "blocks_served": "BD Block, Mech Block", "timings_json": [{"stop": "Teppakulam", "time": "07:35 AM"}, {"stop": "TVK", "time": "07:50 AM"}, {"stop": "Venkateswara", "time": "08:05 AM"}, {"stop": "No 1 Tollgate", "time": "08:20 AM"}]},
        {"route_no": "3", "source": "Anna Statue", "destination": "Main Campus", "blocks_served": "MBA Block, RV Block", "timings_json": [{"stop": "Anna Statue", "time": "07:40 AM"}, {"stop": "Ibrahim Park", "time": "07:55 AM"}, {"stop": "Melachinthamani", "time": "08:15 AM"}]},
        {"route_no": "4", "source": "Laxman Stop", "destination": "Main Campus", "blocks_served": "Mech Block, BD Block", "timings_json": [{"stop": "Laxman Stop", "time": "07:20 AM"}, {"stop": "Thillai Nagar", "time": "07:35 AM"}, {"stop": "GH", "time": "07:50 AM"}, {"stop": "Central Bus Stand", "time": "08:05 AM"}, {"stop": "Mannarpuram", "time": "08:25 AM"}]},
        {"route_no": "5", "source": "Woraiyur", "destination": "Main Campus", "blocks_served": "KS Block, MBA Block", "timings_json": [{"stop": "Woraiyur", "time": "07:45 AM"}, {"stop": "Salai Road", "time": "08:05 AM"}, {"stop": "Main Gate", "time": "08:25 AM"}]},
        {"route_no": "6", "source": "Somarasampettai", "destination": "Main Campus", "blocks_served": "RV Block", "timings_json": [{"stop": "Somarasampettai", "time": "07:30 AM"}, {"stop": "Uyyakondan Thirumalai", "time": "08:00 AM"}]},
        {"route_no": "7", "source": "Dheeran Nagar", "destination": "Main Campus", "blocks_served": "KS Block, BD Block", "timings_json": [{"stop": "Dheeran Nagar Main", "time": "07:50 AM"}, {"stop": "Bypass Junction", "time": "08:10 AM"}]},
        {"route_no": "8", "source": "HAPP", "destination": "Main Campus", "blocks_served": "Mech Block, MBA Block", "timings_json": [{"stop": "HAPP Gate", "time": "07:30 AM"}, {"stop": "Airport", "time": "08:00 AM"}, {"stop": "Udayanpatti", "time": "08:15 AM"}]},
        {"route_no": "9", "source": "RPF", "destination": "Main Campus", "blocks_served": "RV Block, KS Block", "timings_json": [{"stop": "RPF Gate", "time": "07:40 AM"}, {"stop": "J K Nagar", "time": "07:55 AM"}, {"stop": "K K Nagar", "time": "08:15 AM"}]},
        {"route_no": "10", "source": "Srirangam", "destination": "Main Campus", "blocks_served": "BD Block, Mech Block", "timings_json": [{"stop": "Srirangam Temple Arch", "time": "07:30 AM"}, {"stop": "Thiruvanaikoil", "time": "07:40 AM"}, {"stop": "No 1 Tollgate", "time": "07:55 AM"}, {"stop": "Campus Main Gate", "time": "08:20 AM"}]},
        {"route_no": "11", "source": "Manapparai", "destination": "Main Campus", "blocks_served": "MBA Block, RV Block", "timings_json": [{"stop": "Manapparai Bus Stand", "time": "07:15 AM"}, {"stop": "Highway Stop", "time": "07:45 AM"}]},
        {"route_no": "12", "source": "Thanjavur", "destination": "Main Campus", "blocks_served": "KS Block, BD Block", "timings_json": [{"stop": "Thanjavur Old Bus Stand", "time": "07:00 AM"}, {"stop": "New Bus Stand", "time": "07:20 AM"}, {"stop": "Vallam", "time": "07:40 AM"}]},
        {"route_no": "13", "source": "Thuvakudi", "destination": "Main Campus", "blocks_served": "Mech Block, MBA Block", "timings_json": [{"stop": "Thuvakudi", "time": "07:30 AM"}, {"stop": "BHEL", "time": "07:50 AM"}, {"stop": "Thiruverumbur", "time": "08:10 AM"}]},
        {"route_no": "14", "source": "Kattur", "destination": "Main Campus", "blocks_served": "RV Block, KS Block", "timings_json": [{"stop": "Kattur Main", "time": "07:40 AM"}, {"stop": "Pappakurichi", "time": "08:05 AM"}]},
        {"route_no": "15", "source": "Oil Mill", "destination": "Main Campus", "blocks_served": "BD Block, Mech Block", "timings_json": [{"stop": "Oil Mill", "time": "07:45 AM"}, {"stop": "SIT", "time": "08:00 AM"}, {"stop": "Palpannai", "time": "08:15 AM"}, {"stop": "Senthamangalam", "time": "08:30 AM"}]},
        {"route_no": "16", "source": "Girls Hostel Block A", "destination": "Campus Labs", "blocks_served": "KS Block, MBA Block", "timings_json": [{"stop": "Hostel A Gate", "time": "08:15 AM"}, {"stop": "Mess Hall", "time": "08:25 AM"}]},
        {"route_no": "17", "source": "Girls Hostel Block B", "destination": "Campus Labs", "blocks_served": "RV Block, BD Block", "timings_json": [{"stop": "Hostel B Gate", "time": "08:15 AM"}, {"stop": "Mess Hall", "time": "08:25 AM"}]},
        {"route_no": "18", "source": "Boys Hostel Block C", "destination": "Campus Labs", "blocks_served": "Mech Block, KS Block", "timings_json": [{"stop": "Hostel C Gate", "time": "08:15 AM"}, {"stop": "Main Arch", "time": "08:25 AM"}]},
        {"route_no": "19", "source": "IG Statue", "destination": "Main Campus", "blocks_served": "BD Block, Mech Block", "timings_json": [{"stop": "IG Statue", "time": "07:50 AM"}, {"stop": "Cantonment", "time": "08:05 AM"}]},
        {"route_no": "20", "source": "Geetha Nagar", "destination": "Main Campus", "blocks_served": "MBA Block, RV Block", "timings_json": [{"stop": "Geetha Nagar", "time": "07:45 AM"}, {"stop": "Bishop Heber Stop", "time": "08:10 AM"}]},
        {"route_no": "21", "source": "Collector Office", "destination": "Main Campus", "blocks_served": "KS Block, BD Block", "timings_json": [{"stop": "Collector Office", "time": "07:40 AM"}, {"stop": "Edamalaipatti Pudur", "time": "08:05 AM"}]},
        {"route_no": "22", "source": "Boys Hostel Block D", "destination": "Campus Labs", "blocks_served": "Mech Block, MBA Block", "timings_json": [{"stop": "Hostel D Gate", "time": "08:15 AM"}, {"stop": "Sports Ground", "time": "08:25 AM"}]},
        {"route_no": "23", "source": "Trichy Town", "destination": "Main Campus", "blocks_served": "MBA Block, BD Block", "timings_json": [{"stop": "Town Hall", "time": "07:30 AM"}, {"stop": "Main Guard Gate", "time": "08:00 AM"}]},
        {"route_no": "24", "source": "Kottapattu", "destination": "Main Campus", "blocks_served": "RV Block, Mech Block", "timings_json": [{"stop": "Kottapattu Bus Stop", "time": "07:55 AM"}, {"stop": "TVS Tollgate", "time": "08:10 AM"}]},
    ]
    routes_map = {}
    for item in routes_data:
        obj, _ = BusRoute.objects.update_or_create(
            route_no=item["route_no"],
            defaults={
                "source": item["source"],
                "destination": item["destination"],
                "blocks_served": item["blocks_served"],
                "timings_json": item["timings_json"],
            },
        )
        routes_map[item["route_no"]] = obj
    print(f"Seeded {len(routes_map)} bus routes.")

    # 2. Seed Hostels Directory
    hostels_data = [
        {
            "name": "Kaveri Boys Hostel (Block A)",
            "type": "boys",
            "warden_name": "Dr. Ramesh Kumar",
            "contact": "9876543201",
            "location": "North Residential Zone, Gate 3",
            "rules": "1. Curfew: 9:30 PM.\n2. Biometric attendance at 9:15 PM.\n3. No high-wattage electrical appliances in rooms.\n4. Visitors allowed only in reception lounge."
        },
        {
            "name": "Vaigai Boys Hostel (Block B)",
            "type": "boys",
            "warden_name": "Prof. Senthil Nathan",
            "contact": "9876543202",
            "location": "North Residential Zone, Near Indoor Stadium",
            "rules": "1. Curfew: 9:30 PM.\n2. Quiet study hours: 10:00 PM - 6:00 AM.\n3. Outpass approval required via portal."
        },
        {
            "name": "Cauvery Annex Boys Hostel (PG & Seniors)",
            "type": "boys",
            "warden_name": "Mr. Prakash Rajendran",
            "contact": "9876543203",
            "location": "East Residential Wing, Behind Sports Complex",
            "rules": "1. Curfew: 10:00 PM.\n2. High-speed Wi-Fi and 24/7 reading room.\n3. Keep corridors clean and ID visible."
        },
        {
            "name": "Ganga Girls Hostel (Block A)",
            "type": "girls",
            "warden_name": "Dr. Anita Sharma",
            "contact": "9876543204",
            "location": "South Residential Campus, Near Dispensary",
            "rules": "1. Curfew: 8:30 PM.\n2. Attendance roll-call at 8:45 PM.\n3. Parents/guardians permitted in visitor lobby with ID."
        },
        {
            "name": "Yamuna Girls Hostel (Block B)",
            "type": "girls",
            "warden_name": "Mrs. Kavitha Subramanian",
            "contact": "9876543205",
            "location": "South Residential Campus, Garden Wing",
            "rules": "1. Curfew: 8:30 PM.\n2. Mess timings: 7:30 AM, 12:30 PM, 7:30 PM.\n3. Weekend home-leave requires parent confirmation."
        },
        {
            "name": "Narmada Girls Hostel (International & PG)",
            "type": "girls",
            "warden_name": "Dr. Lakshmi Narayanan",
            "contact": "9876543206",
            "location": "West Residential Wing, Opposite Library",
            "rules": "1. Curfew: 9:00 PM.\n2. Study lounge open 24/7.\n3. Laundry and fitness room available on Ground Floor."
        },
    ]
    hostels_map = {}
    for h in hostels_data:
        obj, _ = Hostel.objects.update_or_create(
            name=h["name"],
            defaults={
                "type": h["type"],
                "warden_name": h["warden_name"],
                "contact": h["contact"],
                "location": h["location"],
                "rules": h["rules"],
            },
        )
        hostels_map[h["name"]] = obj
    print(f"Seeded {len(hostels_map)} hostels.")

    # 3. Seed Campus Directory
    campus_data = [
        {"name": "RV Block (Research & Vision)", "location": "West Campus Gate 2", "category": "classroom", "description": "Houses the AI Lab, Computer Vision Center, Neural Networks Lab, and Advanced GenAI Computing Clusters."},
        {"name": "KS Block (Knowledge & Sciences)", "location": "East Campus Annex", "category": "classroom", "description": "Houses the Physics Lab, Chemistry Lab, Biotechnology Research Labs, and First-Year classrooms."},
        {"name": "BD Block (Big Data & Computing)", "location": "North Campus Quad", "category": "classroom", "description": "Houses the Cloud Computing Lab, Cyber Security Lab, IoT Sensor Lab, and Database Systems Labs."},
        {"name": "Mech Block (Mechanical Engineering)", "location": "South Campus Workshop Area", "category": "classroom", "description": "Houses the CAD/CAM Laboratory, CNC Machining Workshop, Robotics Lab, and Fluid Dynamics Center."},
        {"name": "MBA Block (Business Administration)", "location": "Central Campus Tower 2", "category": "classroom", "description": "Houses the Financial Analytics Lab, Business Simulation Center, Mock Boardroom, and Seminar Halls."},
        {"name": "AI & Robotics Innovation Lab", "location": "RV Block, 2nd Floor, Room 204", "category": "lab", "description": "Equipped with GPU workstations, Jetson Nano kits, and robotic arms for student research projects."},
        {"name": "Cloud & Cybersecurity Lab", "location": "BD Block, 3rd Floor, Room 310", "category": "lab", "description": "Dedicated lab for ethical hacking simulations, DevOps pipelines, and distributed systems."},
        {"name": "Dean Academic Office", "location": "Main Admin Block, 1st Floor, Room 101", "category": "office", "description": "Academic approvals, bonafide certificates, transcripts, and course registration assistance."},
        {"name": "Controller of Examinations (CoE)", "location": "Main Admin Block, 2nd Floor, Room 205", "category": "office", "description": "Exam timetables, hall tickets, revaluation requests, and semester grade sheets."},
        {"name": "Training & Placement Cell", "location": "MBA Block, Ground Floor, Wing B", "category": "office", "description": "Campus recruitment drives, mock interviews, internship letters, and corporate relations."},
        {"name": "Central Knowledge Library", "location": "Central Plaza, Ground to 3rd Floor", "category": "utility", "description": "Open 8:00 AM to 9:00 PM. 85,000+ books, IEEE/Springer digital access, and quiet study pods."},
        {"name": "Campus Food Court & Cafeteria", "location": "Between KS Block & Sports Ground", "category": "utility", "description": "Multi-cuisine hygienic dining court, fresh juice bar, and coffee kiosk open 7:30 AM - 8:30 PM."},
        {"name": "24/7 Health & Wellness Clinic", "location": "Near South Residential Gate", "category": "utility", "description": "On-campus doctor, emergency ambulance service, first-aid, and student counseling desk."},
    ]
    for item in campus_data:
        CampusInfo.objects.update_or_create(
            name=item["name"],
            defaults={
                "location": item["location"],
                "category": item["category"],
                "description": item["description"],
            },
        )
    print(f"Seeded {len(campus_data)} campus directory entries.")

    # 4. Seed Academic Calendar
    calendar_data = [
        {"event_date": date(2026, 8, 3), "description": "Freshman Orientation & Commencement of Odd Semester", "event_type": "academic_activity", "day_order": "I", "department": "All", "section": "All"},
        {"event_date": date(2026, 8, 4), "description": "Regular Classes & Club Fair Registration", "event_type": "academic_activity", "day_order": "II", "department": "All", "section": "All"},
        {"event_date": date(2026, 8, 5), "description": "Regular Classes & Lab Orientation", "event_type": "academic_activity", "day_order": "III", "department": "All", "section": "All"},
        {"event_date": date(2026, 8, 6), "description": "Regular Classes & Mentor-Mentee Meeting", "event_type": "academic_activity", "day_order": "IV", "department": "All", "section": "All"},
        {"event_date": date(2026, 8, 7), "description": "Regular Classes & Department Induction", "event_type": "academic_activity", "day_order": "V", "department": "All", "section": "All"},
        {"event_date": date(2026, 8, 15), "description": "Independence Day Celebration & Holiday", "event_type": "holiday", "day_order": None, "department": "All", "section": "All"},
        {"event_date": date(2026, 8, 28), "description": "Club Expo & Project Idea Pitching Day", "event_type": "academic_activity", "day_order": "IV", "department": "All", "section": "All"},
        {"event_date": date(2026, 9, 14), "description": "Vinayagar Chaturthi Holiday", "event_type": "holiday", "day_order": None, "department": "All", "section": "All"},
        {"event_date": date(2026, 9, 21), "description": "Internal Assessment I (CIA-1) Begins", "event_type": "exam", "day_order": "I", "department": "All", "section": "All"},
        {"event_date": date(2026, 9, 25), "description": "Internal Assessment I (CIA-1) Concludes", "event_type": "exam", "day_order": "V", "department": "All", "section": "All"},
        {"event_date": date(2026, 10, 2), "description": "Gandhi Jayanti National Holiday", "event_type": "holiday", "day_order": None, "department": "All", "section": "All"},
        {"event_date": date(2026, 10, 15), "description": "FreshVerse Tech Symposium & HackVerse 2026", "event_type": "academic_activity", "day_order": "III", "department": "All", "section": "All"},
        {"event_date": date(2026, 10, 20), "description": "Ayudha Pooja & Vijayadashami Break", "event_type": "holiday", "day_order": None, "department": "All", "section": "All"},
        {"event_date": date(2026, 11, 2), "description": "Internal Assessment II (CIA-2) Begins", "event_type": "exam", "day_order": "I", "department": "All", "section": "All"},
        {"event_date": date(2026, 11, 8), "description": "Deepavali Festival Holiday", "event_type": "holiday", "day_order": None, "department": "All", "section": "All"},
        {"event_date": date(2026, 11, 18), "description": "Model Practical Examinations", "event_type": "exam", "day_order": "IV", "department": "All", "section": "All"},
        {"event_date": date(2026, 11, 27), "description": "Last Working Day of Odd Semester", "event_type": "academic_activity", "day_order": "V", "department": "All", "section": "All"},
        {"event_date": date(2026, 12, 7), "description": "End-Semester University Theory Examinations", "event_type": "exam", "day_order": None, "department": "All", "section": "All"},
    ]
    for item in calendar_data:
        AcademicCalendar.objects.update_or_create(
            event_date=item["event_date"],
            description=item["description"],
            defaults={
                "event_type": item["event_type"],
                "day_order": item["day_order"],
                "department": item["department"],
                "section": item["section"],
            },
        )
    print(f"Seeded {len(calendar_data)} academic calendar entries.")

    # 5. Seed Clubs & Committees
    clubs_data = [
        {
            "name": "AI & ML Innovators Club",
            "description": "Hands-on workshops on Generative AI, LLMs, Computer Vision, Kaggle competitions, and weekly paper reading circles.",
            "coordinator_name": "Dr. A. Delphin Carolina Rani",
            "contact_email": "aiml.club@freshverse.in",
        },
        {
            "name": "CodeCraft Competitive Programming Club",
            "description": "Weekly DSA contests, LeetCode bootcamps, ICPC preparation, and full-stack open-source hackathons.",
            "coordinator_name": "Mr. P. Manikandan",
            "contact_email": "codecraft@freshverse.in",
        },
        {
            "name": "Robotics & IoT Society",
            "description": "Build autonomous rovers, drones, Arduino/ESP32 smart-campus prototypes, and compete in national robotics fests.",
            "coordinator_name": "Dr. Robert Dsouza",
            "contact_email": "robotics@freshverse.in",
        },
        {
            "name": "CyberShield Security Guild",
            "description": "Capture The Flag (CTF) challenges, ethical hacking labs, network defense workshops, and bug bounty mentorship.",
            "coordinator_name": "Mr. S. Amirthalingam",
            "contact_email": "cybershield@freshverse.in",
        },
        {
            "name": "Cultural & Fine Arts Committee",
            "description": "Organizes annual cultural fest, music band nights, dance showcases, drama theatre, photography, and art exhibitions.",
            "coordinator_name": "Ms. JJ. Arul Sheela",
            "contact_email": "cultural@freshverse.in",
        },
        {
            "name": "Sports & Athletics Committee",
            "description": "Inter-collegiate tournaments for cricket, football, basketball, badminton, chess, and annual Sports Day.",
            "coordinator_name": "Mr. R. Karthikeyan",
            "contact_email": "sports@freshverse.in",
        },
        {
            "name": "Entrepreneurship & Startup Cell (E-Cell)",
            "description": "Startup pitch nights, founder fireside chats, incubation support, and prototype funding mentorship.",
            "coordinator_name": "Dr. B. Rethina Kumar",
            "contact_email": "ecell@freshverse.in",
        },
        {
            "name": "NSS & Social Outreach Committee",
            "description": "Community service drives, blood donation camps, rural digital literacy programs, and green-campus initiatives.",
            "coordinator_name": "Mrs. Priya Gopalan",
            "contact_email": "nss@freshverse.in",
        },
    ]
    for c in clubs_data:
        Club.objects.update_or_create(
            name=c["name"],
            defaults={
                "description": c["description"],
                "coordinator_name": c["coordinator_name"],
                "contact_email": c["contact_email"],
            },
        )
    print(f"Seeded {len(clubs_data)} clubs & committees.")

    # 6. Seed Faculty Directory (including CSE(AI&ML) Sem V Timetable Staff)
    faculty_data = [
        {"name": "Dr. Anita Sharma", "email": "anita.cse@freshverse.in", "department": "CSE", "designation": "Professor & Dean Academics", "cabin": "BD Block 204", "phone": "9845123067", "semesters": "All"},
        {"name": "Dr. A. Delphin Carolina Rani", "email": "delphin.aiml@freshverse.in", "department": "CSE(AI&ML)", "designation": "Professor & Head (AI&ML)", "cabin": "BD II 104", "phone": "9845123071", "semesters": "5"},
        {"name": "Mr. P. Manikandan", "email": "manikandan.aiml@freshverse.in", "department": "CSE(AI&ML)", "designation": "Assistant Professor", "cabin": "BD Block 208", "phone": "9845123072", "semesters": "5"},
        {"name": "Mr. S. Amirthalingam", "email": "amirthalingam.aiml@freshverse.in", "department": "CSE(AI&ML)", "designation": "Assistant Professor & Mentor", "cabin": "BD Block 105", "phone": "9845123073", "semesters": "5"},
        {"name": "Ms. J.J. Arul Sheela", "email": "arulsheela.aiml@freshverse.in", "department": "CSE(AI&ML)", "designation": "Assistant Professor & Class Co-ordinator", "cabin": "BD Block 106", "phone": "9845123074", "semesters": "5"},
        {"name": "Ms. S. Srimathi", "email": "srimathi.aiml@freshverse.in", "department": "CSE(AI&ML)", "designation": "Assistant Professor & Mentor", "cabin": "BD Block 107", "phone": "9845123075", "semesters": "5"},
        {"name": "Ms. L. Manimegalai", "email": "manimegalai.aiml@freshverse.in", "department": "CSE(AI&ML)", "designation": "Assistant Professor", "cabin": "BD Block 108", "phone": "9845123076", "semesters": "5"},
        {"name": "Dr. B. Rethina Kumar", "email": "rethina.cse@freshverse.in", "department": "CSE(AI&ML)", "designation": "Associate Professor", "cabin": "BD Block 305", "phone": "9845123099", "semesters": "5"},
        {"name": "Dr. T. Prabha (T&P)", "email": "prabha.tp@freshverse.in", "department": "Training & Placement", "designation": "Aptitude Trainer", "cabin": "MBA Block T&P", "phone": "9845123080", "semesters": "All"},
        {"name": "Mr. C. Gnanadesikan (T&P)", "email": "gnanadesikan.tp@freshverse.in", "department": "Training & Placement", "designation": "Verbal Trainer", "cabin": "MBA Block T&P", "phone": "9845123081", "semesters": "All"},
        {"name": "Dr. Robert Dsouza", "email": "robert.ece@freshverse.in", "department": "ECE", "designation": "Professor & Head (ECE)", "cabin": "KS Block A1", "phone": "9123456780", "semesters": "All"},
        {"name": "Mrs. Priya Gopalan", "email": "priya.maths@freshverse.in", "department": "Basic Sciences", "designation": "Assistant Professor", "cabin": "KS Block 114", "phone": "8907654321", "semesters": "All"},
    ]
    faculty_map = {}
    for f in faculty_data:
        obj, _ = Faculty.objects.update_or_create(
            email=f["email"],
            defaults={
                "name": f["name"],
                "department": f["department"],
                "designation": f["designation"],
                "cabin": f["cabin"],
                "phone": f["phone"],
                "semesters": f["semesters"],
            },
        )
        faculty_map[f["name"]] = obj
    print(f"Seeded {len(faculty_map)} faculty records.")

    # 6b. Seed Exact CSE(AI&ML) Sem V Timetable (2026-27 Odd Sem, Hall: BD II 104)
    day_order_to_weekday = {"I": "Monday", "II": "Tuesday", "III": "Wednesday", "IV": "Thursday", "V": "Friday"}
    period_times = {
        1: (time(9, 15), time(10, 5)),
        2: (time(10, 5), time(10, 55)),
        "b1": (time(10, 55), time(11, 5)),
        3: (time(11, 5), time(11, 55)),
        4: (time(11, 55), time(12, 45)),
        "lunch": (time(12, 45), time(13, 25)),
        5: (time(13, 25), time(14, 15)),
        6: (time(14, 15), time(15, 5)),
        "b2": (time(15, 5), time(15, 15)),
        7: (time(15, 15), time(16, 0)),
        8: (time(16, 0), time(16, 45)),
    }

    subjects = {
        "24AL501": ("Computer Networks Security", "class", "Mr. P. Manikandan"),
        "24AD401": ("Machine Learning", "class", "Mr. S. Amirthalingam"),
        "24CS502": ("Web Technologies", "class", "Ms. J.J. Arul Sheela"),
        "24CS503": ("Object Oriented Software Engineering", "class", "Ms. S. Srimathi"),
        "24AD303": ("Introduction to Artificial Intelligence", "class", "Dr. A. Delphin Carolina Rani"),
        "24CS902/24CS901": ("Recommender Systems / Exploratory Data Analysis", "class", "Dr. B. Rethina Kumar"),
        "24AD411/24CS511": ("Machine Learning Lab / Web Technologies Lab", "lab", "Mr. S. Amirthalingam"),
        "24CS902(L)/24CS901(L)": ("Recommender Systems Lab / Exploratory Data Analysis Lab", "lab", "Dr. B. Rethina Kumar"),
        "24CS503(L)/24AD303(L)": ("Object Oriented Software Engineering Lab / Introduction to AI Lab", "lab", "Ms. S. Srimathi"),
        "24EM501": ("Employability Skills III", "class", "Ms. S. Srimathi"),
        "T&P(A)": ("Training & Placement (Aptitude)", "class", "Dr. T. Prabha (T&P)"),
        "T&P(V)": ("Training & Placement (Verbal)", "class", "Mr. C. Gnanadesikan (T&P)"),
    }

    # Exact grid from Saranathan College of Engineering CSE(AI&ML) Sem V (Hall: BD II 104)
    grid = {
        "I":   {1: "24CS503", 2: "24AD401", 3: "24CS503(L)/24AD303(L)", 4: "24CS503(L)/24AD303(L)", 5: "T&P(A)",          6: "24AD303",              7: "24AD401",         8: "24CS503"},
        "II":  {1: "24AL501", 2: "T&P(V)",  3: "24CS503(L)/24AD303(L)", 4: "24CS503(L)/24AD303(L)", 5: "24CS503",         6: "24AD401",              7: "24CS502",         8: "24CS902/24CS901"},
        "III": {1: "24CS502", 2: "24AD303", 3: "24AL501",               4: "24AD401",               5: "24CS902/24CS901", 6: "24AD411/24CS511",      7: "24AD411/24CS511", 8: "24AD411/24CS511"},
        "IV":  {1: "24AD303", 2: "24AL501", 3: "24CS902/24CS901",       4: "24CS502",               5: "24CS902(L)/24CS901(L)", 6: "24CS902(L)/24CS901(L)", 7: "24CS502",   8: "24AL501"},
        "V":   {1: "24EM501", 2: "24EM501", 3: "24AD303",               4: "24AL501",               5: "24CS503",         6: "24AD411/24CS511",      7: "24AD411/24CS511", 8: "24AD411/24CS511"},
    }

    # Replace any previous CSE(AI&ML) Sem 5 timetable slots cleanly so re-running is idempotent
    Timetable.objects.filter(department="CSE(AI&ML)", semester="5", section="All", batch="2024-2028").delete()
    tt_rows = []
    for do, periods in grid.items():
        weekday = day_order_to_weekday[do]
        for slot_key in (1, 2, "b1", 3, 4, "lunch", 5, 6, "b2", 7, 8):
            st, et = period_times[slot_key]
            if slot_key in ("b1", "b2"):
                tt_rows.append(Timetable(
                    day_of_week=weekday, day_order=do, period_number=0,
                    start_time=st, end_time=et,
                    subject_code="BREAK", subject_name="Break", slot_type="break",
                    faculty=None, department="CSE(AI&ML)", section="All", semester="5", batch="2024-2028",
                ))
            elif slot_key == "lunch":
                tt_rows.append(Timetable(
                    day_of_week=weekday, day_order=do, period_number=0,
                    start_time=st, end_time=et,
                    subject_code="LUNCH", subject_name="Lunch Break", slot_type="lunch",
                    faculty=None, department="CSE(AI&ML)", section="All", semester="5", batch="2024-2028",
                ))
            else:
                code = periods[slot_key]
                title, stype, fac_name = subjects[code]
                tt_rows.append(Timetable(
                    day_of_week=weekday, day_order=do, period_number=slot_key,
                    start_time=st, end_time=et,
                    subject_code=code, subject_name=title, slot_type=stype,
                    faculty=faculty_map.get(fac_name),
                    department="CSE(AI&ML)", section="All", semester="5", batch="2024-2028",
                ))
    Timetable.objects.bulk_create(tt_rows)
    print(f"Seeded {len(tt_rows)} CSE(AI&ML) Sem V timetable slots.")

    # 7. Seed Evaluation Accounts (Students, Admins, Extra Superadmin)
    demo_password = "Fresh@123"

    # Extra Superadmins (alongside primary superadmin vsbuvaneshraj06@gmail.com)
    superadmins_spec = [
        {"email": "superadmin@freshverse.in", "first_name": "Campus", "last_name": "Superadmin"},
        {"email": "superadmin2@freshverse.in", "first_name": "Chief", "last_name": "Superadmin"},
    ]
    superadmin_user = None
    for sa in superadmins_spec:
        u, _ = User.objects.update_or_create(
            email=sa["email"],
            defaults={
                "username": sa["email"],
                "first_name": sa["first_name"],
                "last_name": sa["last_name"],
                "role": "admin",
                "is_staff": True,
                "is_superuser": True,
                "is_superadmin": True,
                "is_approved_admin": True,
                "is_approved": True,
                "is_active": True,
            },
        )
        u.set_password(demo_password)
        u.save()
        if superadmin_user is None:
            superadmin_user = u

    # Separate Admin Accounts (non-superadmin)
    admins_spec = [
        {"email": "admin1@freshverse.in", "first_name": "Meena", "last_name": "Krishnan"},
        {"email": "admin2@freshverse.in", "first_name": "Rajesh", "last_name": "Verma"},
    ]
    for adm in admins_spec:
        u, _ = User.objects.update_or_create(
            email=adm["email"],
            defaults={
                "username": adm["email"],
                "first_name": adm["first_name"],
                "last_name": adm["last_name"],
                "role": "admin",
                "is_staff": True,
                "is_superuser": False,
                "is_superadmin": False,
                "is_approved_admin": True,
                "is_approved": True,
                "is_active": True,
            },
        )
        u.set_password(demo_password)
        u.save()

    # Student Group Accounts (student1@freshverse.in ... student4@freshverse.in)
    students_spec = [
        {
            "email": "student1@freshverse.in",
            "first_name": "Aarav",
            "last_name": "Sharma",
            "roll_no": "24AIML001",
            "department": "CSE(AI&ML)",
            "semester": "5",
            "section": "A",
            "batch": "2024-2028",
            "phone": "9876501001",
            "hostel": hostels_map.get("Kaveri Boys Hostel (Block A)"),
            "bus_route": routes_map.get("1"),
        },
        {
            "email": "student2@freshverse.in",
            "first_name": "Priya",
            "last_name": "Nair",
            "roll_no": "24CSE014",
            "department": "CSE",
            "semester": "3",
            "section": "B",
            "batch": "2024-2028",
            "phone": "9876501002",
            "hostel": hostels_map.get("Ganga Girls Hostel (Block A)"),
            "bus_route": routes_map.get("5"),
        },
        {
            "email": "student3@freshverse.in",
            "first_name": "Karthik",
            "last_name": "Rajan",
            "roll_no": "26ECE022",
            "department": "ECE",
            "semester": "1",
            "section": "A",
            "batch": "2026-2030",
            "phone": "9876501003",
            "hostel": None,
            "bus_route": routes_map.get("12"),
        },
        {
            "email": "student4@freshverse.in",
            "first_name": "Divya",
            "last_name": "Menon",
            "roll_no": "23IT008",
            "department": "IT",
            "semester": "5",
            "section": "A",
            "batch": "2023-2027",
            "phone": "9876501004",
            "hostel": hostels_map.get("Yamuna Girls Hostel (Block B)"),
            "bus_route": routes_map.get("16"),
        },
    ]
    for st in students_spec:
        u, _ = User.objects.update_or_create(
            email=st["email"],
            defaults={
                "username": st["email"],
                "first_name": st["first_name"],
                "last_name": st["last_name"],
                "role": "student",
                "is_approved": True,
                "is_superadmin": False,
                "is_approved_admin": False,
                "is_active": True,
            },
        )
        u.set_password(demo_password)
        u.save()

        StudentProfile.objects.update_or_create(
            user=u,
            defaults={
                "roll_no": st["roll_no"],
                "department": st["department"],
                "semester": st["semester"],
                "section": st["section"],
                "batch": st["batch"],
                "phone": st["phone"],
                "hostel": st["hostel"],
                "bus_route": st["bus_route"],
            },
        )
    print("Seeded evaluation accounts (4 students, 2 admins, 1 extra superadmin).")

    # 8. Seed Announcements
    announcements_data = [
        {
            "title": "Welcome to Odd Semester 2026 — Orientation & Timetable Live",
            "content": "Welcome back to FreshVerse! All department timetables, bus routes, and hostel allocations are now updated on the portal.",
            "category": "academic",
        },
        {
            "title": "Club & Committee Registrations Open for All Departments",
            "content": "Explore 8 active campus clubs including AI & ML Innovators, CodeCraft, Robotics Society, and E-Cell under the Clubs Hub.",
            "category": "general",
        },
        {
            "title": "Updated Campus Bus Timings & Route 1–24 Schedule",
            "content": "Students opting for college transport can view stop-by-stop pickup timings in the Transport tab or update their route in Settings.",
            "category": "general",
        },
    ]
    for ann in announcements_data:
        Announcement.objects.get_or_create(
            title=ann["title"],
            defaults={
                "content": ann["content"],
                "category": ann["category"],
                "created_by": superadmin_user,
            },
        )
    print("Seeded announcements.")
    print("All FreshVerse demo data seeded successfully!")


if __name__ == "__main__":
    seed_all()
