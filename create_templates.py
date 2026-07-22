import os

templates = {
    # 1. CAMPUS TOUR
    "campus/overview.html": ("Campus Overview", "Campus Sanctuary", "50 Acres of Innovation & Nature", "Excellence Academy spans 50 solar-powered acres combining architectural elegance, advanced research facilities, and serene green spaces.", [
        ("Solar-Powered Campus", "100% of our energy is harvested from on-site photovoltaic installations.", "fa-solar-panel"),
        ("Smart Infrastructure", "Fiber-optic backbone, AI climate control, and 24/7 security monitoring.", "fa-network-wired"),
        ("Serene Ecosystem", "Botanical gardens, reflective ponds, and outdoor learning amphitheaters.", "fa-tree")
    ], "Schedule a Tour", "/admissions/schedule-tour"),

    "campus/classrooms.html": ("Smart Classrooms", "Active Learning Suites", "Technology-Infused Learning Spaces", "Every classroom features interactive 4K displays, ergonomic furniture, spatial acoustic treatments, and high-speed fiber connectivity.", [
        ("Interactive 4K Displays", "Real-time digital annotation and collaborative student canvas sharing.", "fa-desktop"),
        ("Spatial Acoustics", "Engineered sound baffling ensuring crisp teacher audibility across all seats.", "fa-volume-high"),
        ("Flex-Furniture Layouts", "Modular desks supporting rapid transition between lecture and group work.", "fa-sliders")
    ], "Book a Classroom Visit", "/admissions/schedule-tour"),

    "campus/map.html": ("Campus Map", "Interactive Navigation", "Explore Our 50-Acre Campus Grounds", "Locate academic halls, athletics arenas, dining commons, research laboratories, and student residences.", [
        ("North Quad", "STEM Research Pavilion, Observatory, and Computer Science Suites.", "fa-compass"),
        ("South Quad", "Humanities Hall, Library, and Socratic Debate Chambers.", "fa-book-open"),
        ("West Arena", "Sports Complex, Olympic Pool, and Varsity Stadium.", "fa-trophy")
    ], "Plan Your Visit", "/admissions/schedule-tour"),

    "campus/dining.html": ("Dining & Nutrition", "Nourishing Body & Mind", "Farm-to-Table Organic Culinary Excellence", "Nutritional excellence prepared fresh daily by executive chefs in zero-waste organic kitchens.", [
        ("100% Organic Produce", "Sourced locally from regional sustainable agriculture partners.", "fa-carrot"),
        ("Zero Processed Sugar", "Menus curated by pediatric nutritionists for sustained cognitive energy.", "fa-apple-whole"),
        ("3 Chef Dining Halls", "Spacious glass-walled dining rooms with dietary customization stations.", "fa-utensils")
    ], "View Nutrition Menus", "/contact"),

    "campus/sports.html": ("Sports Complex", "Athletic Excellence", "Championship Facilities & Aquatic Arenas", "A 100,000 sq ft athletic complex featuring an Olympic 50m pool, indoor hardwood arenas, and high-performance training suites.", [
        ("Olympic Aquatic Center", "8-lane heated competition pool with underwater telemetry cameras.", "fa-water"),
        ("Performance Gym", "Strength, agility, and biometric conditioning coached by former pros.", "fa-dumbbell"),
        ("Varsity Stadium", "All-weather turf field with 3,000-seat grandstand and LED stadium lights.", "fa-flag-checkered")
    ], "Discover Athletics", "/community/athletics"),

    "campus/auditorium.html": ("Auditorium & Arts", "Creative Stage", "1,200-Seat Acoustic Masterpiece", "Equipped with Dolby Atmos spatial audio, motorized rigging, dynamic laser projection, and orchestra pit.", [
        ("1,200 Seating Capacity", "Plush ergonomic seating with unobstructed line-of-sight to center stage.", "fa-masks-theater"),
        ("Spatial Audio Matrix", "Acoustically tuned wood paneling for rich orchestral reverberation.", "fa-music"),
        ("50+ Annual Shows", "Student theatre productions, guest lectures, and symphony concerts.", "fa-microphone")
    ], "View Events Calendar", "/community/events-calendar"),

    "campus/virtual_tour.html": ("Virtual Tour", "Digital Campus Experience", "Explore Excellence Academy Virtually", "Immerse yourself in 360-degree interactive video walkthroughs of our campus grounds, labs, and athletic fields.", [
        ("360 Degree Views", "Explore full 360-degree panoramas of key campus buildings.", "fa-vr-cardboard"),
        ("Live Student Guides", "Interactive commentary recorded by current student ambassadors.", "fa-headset"),
        ("Lab Walkthroughs", "Peek inside active robotics labs, sound studios, and solar observatories.", "fa-flask")
    ], "Book an In-Person Tour", "/admissions/schedule-tour"),


    # 2. ACADEMICS
    "academics/stem_robotics.html": ("STEM & Robotics", "Innovators of Tomorrow", "Advanced Robotics & AI Research Program", "Hands-on engineering, autonomous system programming, and competitive robotics team excellence.", [
        ("Autonomous Systems Lab", "ROS2, Python, and NVIDIA Jetson robotics development hardware.", "fa-robot"),
        ("3D Fabrication Suite", "Industrial SLA/FDM printers, CNC mills, and laser cutters.", "fa-gears"),
        ("Global Robotics Competitions", "Annual participation in FIRST Robotics and International AI Summits.", "fa-trophy")
    ], "Apply for STEM Cohort", "/admissions/how-to-apply"),

    "academics/humanities_ethics.html": ("Humanities & Ethics", "Socratic Inquiry", "Critical Prose & Global Moral Leadership", "Rigorous investigation of classical philosophy, modern ethics, global diplomacy, and literature.", [
        ("Socratic Debate Circles", "Roundtable discussions analyzing fundamental philosophical questions.", "fa-comments"),
        ("Global Diplomacy Seminar", "Model UN and international relations analytical coursework.", "fa-earth-americas"),
        ("Published Student Journals", "Peer-reviewed humanities essays published annually in our journal.", "fa-book")
    ], "View Curriculum Overview", "/academics/course-catalog"),

    "academics/fine_arts.html": ("Fine Arts & Sound", "Artistic Vision", "Symphonic Music, Visual Media & Studio Arts", "A comprehensive fine arts academy cultivating vocalists, instrumentalists, painters, and digital visual artists.", [
        ("Symphony Orchestra", "80-piece student orchestra performing classical and contemporary works.", "fa-drum"),
        ("Digital Media Lab", "Pro Tools, Logic Pro, and DaVinci Resolve audio/video suites.", "fa-sliders"),
        ("Gallery Exhibitions", "Bi-annual art exhibitions showcasing student paintings and sculpture.", "fa-palette")
    ], "Explore Fine Arts", "/campus/auditorium"),

    "academics/venture_incubator.html": ("Venture Incubator", "Student Entrepreneurship", "Turn Ideas Into Impactful Startups", "Our student incubator provides seed micro-funding, legal mentorship, and executive advisory for high-impact student startups.", [
        ("$50K Seed Pool", "Annual micro-grants awarded to viable student social and tech ventures.", "fa-seedling"),
        ("Executive Mentorship", "Weekly 1-on-1 coaching with Silicon Valley and global venture founders.", "fa-user-tie"),
        ("Pitch Day Summit", "Live pitch presentations to angel investors and philanthropic partners.", "fa-chart-line")
    ], "Submit Venture Idea", "/contact"),

    "academics/grade_levels.html": ("Grade Levels", "Educational Pathway", "Middle & Senior High School Programs", "Structured academic pathways tailored for early adolescent discovery and pre-university mastery.", [
        ("Middle School (Grades 6-8)", "Foundational inquiry, interdisciplinary science, and character building.", "fa-shapes"),
        ("High School (Grades 9-10)", "Advanced placement entry, honors coursework, and athletic varsity participation.", "fa-graduation-cap"),
        ("Senior Academy (Grades 11-12)", "Capstones, university research fellowships, and global internships.", "fa-award")
    ], "Apply for Admission", "/admissions/how-to-apply"),

    "academics/course_catalog.html": ("Course Catalog", "Academic Syllabus", "Comprehensive Course Selection Guide", "Over 120 elective and core courses spanning advanced mathematics, quantum mechanics, ethics, bio-engineering, and fine arts.", [
        ("Advanced Placement (AP)", "24 AP course offerings with a 94% exam score pass rate.", "fa-star"),
        ("Interdisciplinary Capstones", "Self-directed senior research thesis under faculty advisor guidance.", "fa-feather-pointed"),
        ("Dual-Enrollment Credits", "Earn transferable college credits with partner research universities.", "fa-building-columns")
    ], "Download Full PDF Catalog", "/contact"),

    "academics/learning_philosophy.html": ("Learning Philosophy", "Pedagogical Foundation", "Inquiry-Based Holistic Education", "We combine Socratic inquiry with hands-on STEM experimentation and rigorous ethics to cultivate wise, courageous global citizens.", [
        ("Intellectual Curiosity", "Encouraging students to ask profound questions rather than memorize answers.", "fa-lightbulb"),
        ("Moral Courage", "Integrating ethics into science, AI, business, and civic governance.", "fa-shield-halved"),
        ("Holistic Balance", "Equal emphasis on academic rigor, physical health, and emotional well-being.", "fa-scale-balanced")
    ], "Meet Our Educators", "/faculty/meet-the-faculty"),

    "academics/library.html": ("Library & Knowledge Commons", "Wisdom Vault", "40,000 Volumes & Digital Research Portals", "A serene multi-level library featuring quiet study pods, rare manuscript archives, and subscriptions to top academic journal databases.", [
        ("40,000+ Physical Volumes", "Curated collection spanning literature, science, history, and philosophy.", "fa-book-bookmark"),
        ("Global Journal Access", "JSTOR, IEEE Xplore, and PubMed access for all enrolled students.", "fa-globe"),
        ("Quiet Study Pods", "Acoustically isolated glass pods for deep individual concentration.", "fa-user-lock")
    ], "Explore Campus Facilities", "/campus/overview"),

    "academics/research_labs.html": ("Research Labs", "Scientific Discovery", "State-of-the-Art Research Laboratories", "University-grade laboratories supporting molecular biology, quantum optics, material science, and solar energy research.", [
        ("Bio-Tech & Genetics Lab", "Gene sequencing equipment and laminar flow tissue culture hoods.", "fa-dna"),
        ("Quantum Optics Bench", "Laser interferometers and optical tables for photonics experiments.", "fa-bolt-lightning"),
        ("Cleanroom Suite", "ISO Class 6 micro-fabrication cleanroom for semiconductor research.", "fa-microscope")
    ], "Schedule a Research Tour", "/admissions/schedule-tour"),

    "academics/study_abroad.html": ("Study Abroad & Exchange", "Global Citizenship", "International Academic Exchange Programs", "Partner programs with prestigious academies in Oxford, Geneva, Tokyo, and Singapore for transformative semester exchanges.", [
        ("Oxford Humanities Seminar", "4-week summer residential study at Oxford University colleges.", "fa-landmark"),
        ("Tokyo Tech Exchange", "Semester exchange focusing on robotics and sustainable urban engineering.", "fa-city"),
        ("Geneva Diplomacy Track", "Direct exposure to UN agencies and international non-profit summits.", "fa-handshake")
    ], "Inquire About Exchange", "/contact"),


    # 3. ADMISSIONS
    "admissions/how_to_apply.html": ("How to Apply", "Admissions Guide", "Step-by-Step Application Process", "Join the Excellence Academy family through our clear, holistic four-step application process.", [
        ("Step 1: Submit Inquiry", "Fill out our online dossier and request your candidate portal login.", "fa-1"),
        ("Step 2: Campus Experience", "Attend an open house or schedule your personalized campus tour.", "fa-2"),
        ("Step 3: Student Dialogue", "Participate in an informal conversation evaluating mutual alignment.", "fa-3"),
        ("Step 4: Formal Decision", "Receive your admissions decision and complete enrollment forms.", "fa-4")
    ], "Start Application Now", "/contact"),

    "admissions/timeline.html": ("Admissions Timeline", "Key Dates & Deadlines", "Academic Year 2026-2027 Schedule", "Keep track of priority deadlines, testing windows, financial aid notification dates, and campus open houses.", [
        ("October 1, 2026", "Applications officially open for Academic Year 2027.", "fa-calendar-plus"),
        ("December 15, 2026", "Priority deadline for international & scholarship candidates.", "fa-clock"),
        ("February 1, 2027", "Regular admissions deadline and financial aid application cutoff.", "fa-calendar-check"),
        ("March 10, 2027", "Admissions decisions and scholarship awards released.", "fa-envelope-open-text")
    ], "Schedule a Tour Before Deadline", "/admissions/schedule-tour"),

    "admissions/tuition_financial_aid.html": ("Tuition & Financial Aid", "Accessible Excellence", "Invest in Your Child's Future", "We are committed to enrolling exceptional students regardless of family financial circumstances through robust need-based aid.", [
        ("Need-Blind Admissions", "Financial aid requests do not impact admissions decisions.", "fa-hand-holding-dollar"),
        ("$2.5M Aid Budget", "Over 35% of enrolled families receive merit or need-based aid.", "fa-sack-dollar"),
        ("Flexible Payment Plans", "Monthly and term installment options for family convenience.", "fa-credit-card")
    ], "Apply for Financial Aid", "/admissions/scholarships"),

    "admissions/schedule_tour.html": ("Schedule a Tour", "Private Campus Visit", "Book Your Personalized Tour", "Experience Excellence Academy in person. Meet counselors, visit active research labs, and tour student dining and athletic facilities.", [
        ("Guided by Ambassadors", "Tours led by articulate current senior students and admissions officers.", "fa-street-view"),
        ("Classroom Observation", "Sit in on a live 30-minute Socratic seminar or STEM lab.", "fa-eye"),
        ("Admissions Consultation", "Private Q&A session with a dedicated admissions director.", "fa-comments")
    ], "Contact Admissions Office", "/contact"),

    "admissions/open_house.html": ("Open House Events", "Community Welcome", "Fall & Spring Open House Gatherings", "Meet department heads, watch live robotics demonstrations, hear our symphony orchestra, and taste farm-to-table cuisine.", [
        ("Interactive Lab Demos", "Live robotics competitions and biology lab demonstrations.", "fa-flask-vial"),
        ("Faculty Panel Discussions", "Hear our deans discuss curriculum philosophy and university placement.", "fa-users-rectangle"),
        ("Student Performances", "Live performances by our theatre troupe and orchestra.", "fa-guitar")
    ], "RSVP for Open House", "/contact"),

    "admissions/virtual_info_sessions.html": ("Virtual Info Sessions", "Global Outreach", "Live Interactive Webinars", "Can't visit in person? Join our live interactive Zoom webinars hosted by admissions deans and current student leaders.", [
        ("Live Q&A Sessions", "Get real-time answers about academics, dorm life, and athletics.", "fa-video"),
        ("Parent-to-Parent Panels", "Hear honest perspectives from current academy parents.", "fa-comments-dollar"),
        ("Recorded Archives", "Access previous webinar recordings on-demand at your convenience.", "fa-circle-play")
    ], "Register for Next Webinar", "/contact"),

    "admissions/faqs.html": ("Admissions FAQs", "Frequently Asked Questions", "Everything You Need to Know", "Answers to common questions regarding entrance requirements, student-to-teacher ratios, transfer credits, and busing.", [
        ("What is the average class size?", "Our average class size is 14 students, ensuring personalized teacher mentorship.", "fa-circle-question"),
        ("Do you offer boarding or day school?", "We offer day school programs with optional evening enrichment and study halls.", "fa-circle-question"),
        ("How are merit scholarships awarded?", "Merit scholarships are evaluated based on application essays, interviews, and portfolio work.", "fa-circle-question")
    ], "Still Have Questions? Contact Us", "/contact"),

    "admissions/scholarships.html": ("Scholarship Programs", "Merit & Talent Awards", "Empowering Visionary Young Leaders", "Specialized scholarship endowments celebrating STEM innovation, artistic genius, athletic honor, and civic service.", [
        ("Founder's Leadership Award", "Full 100% tuition coverage for extraordinary academic & civic leaders.", "fa-crown"),
        ("Aura STEM Fellowship", "75% tuition award for promising female and minority robotics pioneers.", "fa-microchip"),
        ("Juilliard Fine Arts Merit", "50% tuition scholarship for exceptional vocalists and instrumentalists.", "fa-music")
    ], "Apply for Scholarships", "/admissions/how-to-apply"),


    # 4. FACULTY
    "faculty/department_heads.html": ("Department Heads", "Academic Leadership", "Meet Our Distinguished Department Deans", "Renowned scholars and experienced educators steering our core academic departments with vision and passion.", [
        ("STEM Department", "Led by Dr. Eleanor Vance (Ph.D. MIT, former NASA astrophysicist).", "fa-atom"),
        ("Humanities Department", "Led by Prof. Marcus Sterling (M.A. Oxford, published author).", "fa-monument"),
        ("Fine Arts Academy", "Led by Maestra Sophia Chen (Juilliard Graduate, symphony conductor).", "fa-palette")
    ], "View Full Faculty Roster", "/faculty/meet-the-faculty"),

    "faculty/teaching_philosophy.html": ("Teaching Philosophy", "Pedagogical Excellence", "Mentorship Beyond the Classroom", "Our educators are not merely instructors; they are mentors who build character, inspire intellectual passion, and guide university preparation.", [
        ("Mentorship Model", "Every student is assigned a dedicated faculty advisor for 4 full years.", "fa-handshake-angle"),
        ("Socratic Inquiry", "Replacing passive lecturing with dynamic, debate-driven intellectual exploration.", "fa-comments"),
        ("Continuous Research", "Faculty maintain active research and publishing to bring fresh insights into class.", "fa-pen-nib")
    ], "Join Our Teaching Team", "/faculty/careers/why-teach-here"),

    "faculty/job_openings.html": ("Job Openings", "Faculty & Staff Careers", "Current Opportunities at Excellence Academy", "Join an extraordinary academic community that respects, rewards, and empowers visionary educators.", [
        ("Upper School Physics Teacher", "Full-time position overseeing AP Physics and quantum optics lab.", "fa-briefcase"),
        ("Director of Robotics & AI", "Leading our champion robotics team and hardware fabrication suite.", "fa-briefcase"),
        ("Humanities & Philosophy Fellow", "Guiding Socratic debate circles and AP World History.", "fa-briefcase")
    ], "Submit CV & Application", "/contact"),

    "faculty/why_teach_here.html": ("Why Teach Here", "Educator Culture", "Competitive Compensation & Vibrant Culture", "Empowering teachers with small class sizes, generous research sabbaticals, competitive salary packages, and modern facilities.", [
        ("Small Class Sizes (1:8 Ratio)", "Teach small cohorts of 12-14 motivated students without administrative bloat.", "fa-user-group"),
        ("$10,000 Annual PD Grant", "Every faculty member receives yearly funding for international conferences and research.", "fa-graduation-cap"),
        ("State-of-the-Art Labs", "Teach with university-grade equipment, 3D printers, and Dolby audio suites.", "fa-wand-magic-sparkles")
    ], "Explore Job Openings", "/faculty/careers/job-openings"),


    # 5. COMMUNITY
    "community/clubs_activities.html": ("Clubs & Activities", "Student Life", "Over 45 Student-Led Clubs & Societies", "From competitive debate to chess, astronomy, model UN, eco-sustainability, and esports.", [
        ("Robotics & AI Club", "Building autonomous rovers and competing internationally.", "fa-microchip"),
        ("Model United Nations", "Debating global diplomacy in annual university conferences.", "fa-earth-europe"),
        ("Literary Magazine & Press", "Publishing student poetry, short stories, and investigative essays.", "fa-newspaper")
    ], "Explore Campus Life", "/campus/overview"),

    "community/athletics.html": ("Athletics & Sports", "Varsity Honor", "15 Varsity Sports Teams & Championship Glory", "Fostering physical discipline, sportsmanship, and tactical athletic excellence across all grade levels.", [
        ("Varsity Basketball & Soccer", "State-championship winning teams with professional coaching staff.", "fa-basketball"),
        ("Competitive Swimming", "Train in our 8-lane heated 50-meter Olympic aquatic center.", "fa-person-swimming"),
        ("Track & Field / Cross Country", "All-weather track and scenic 5km cross-country campus trails.", "fa-person-running")
    ], "View Sports Facilities", "/campus/sports"),

    "community/events_calendar.html": ("Events Calendar", "Campus Happenings", "Upcoming Performances, Lectures & Competitions", "Never miss a symphony concert, guest speaker lecture, varsity match, or science symposium.", [
        ("Annual Orchestra Concert", "November 14, 2026 at the Auditorium & Arts Center.", "fa-calendar-day"),
        ("Robotics Regional Summit", "December 5, 2026 at North Quad Research Pavilion.", "fa-calendar-day"),
        ("Winter Drama Production", "January 20, 2027 — Shakespeare's 'The Tempest'.", "fa-calendar-day")
    ], "RSVP for an Event", "/contact"),

    "community/alumni_network.html": ("Alumni Network", "Global Impact", "10,000+ Alumni Worldwide", "Our graduates attend Ivy League universities, lead global research labs, found tech unicorns, and serve in international diplomacy.", [
        ("Global Mentorship Portal", "Connect 1-on-1 with senior alumni in medicine, law, and tech.", "fa-network-wired"),
        ("Annual Alumni Reunion", "Gatherings held in New York, London, Tokyo, and on campus.", "fa-champagne-glasses"),
        ("Alumni Innovation Fund", "Supporting university projects founded by academy graduates.", "fa-piggy-bank")
    ], "Read Alumni Stories", "/community/success-stories"),

    "community/success_stories.html": ("Success Stories", "Inspiring Journeys", "Stories of Extraordinary Achievement", "Read how Excellence Academy graduates are changing the world across STEM, law, arts, and public service.", [
        ("Dr. Sarah Lin '18", "Stanford Postdoc developing solar-cell efficiency breakthroughs.", "fa-user-graduate"),
        ("Jameson Croft '15", "Founder of zero-emission ocean freight logistics startup.", "fa-user-ninja"),
        ("Elena Rostova '20", "Concert violinist performing with the London Philharmonic.", "fa-user-astronaut")
    ], "Join Our Community", "/admissions/how-to-apply"),

    "community/parent_portal.html": ("Parent Portal", "Family Engagement", "Real-Time Student Progress & Communication", "A secure digital dashboard where parents can review academic progress, communicate with faculty advisors, and manage lunch balances.", [
        ("Academic Progress Reports", "Real-time visibility into coursework, assignments, and term grades.", "fa-chart-pie"),
        ("Advisor Messaging", "Direct encrypted messaging with your child's faculty advisor.", "fa-message"),
        ("Event Calendar Sync", "Sync school holidays, exam schedules, and varsity games to your personal calendar.", "fa-calendar")
    ], "Access Student Marksheet", "/scorecard"),

    "community/newsletter.html": ("Newsletter & Press", "Campus Chronicle", "Weekly Updates & Highlights", "Subscribe to 'The Academy Chronicle' for weekly photo highlights, principal memos, student achievements, and lunch menus.", [
        ("Weekly Photo Gazette", "High-res photo galleries of classroom projects and athletic matches.", "fa-images"),
        ("Principal Memos", "Direct updates on academic policy, campus improvements, and safety.", "fa-envelope-open-text"),
        ("Student Spotlight", "Weekly feature celebrating outstanding student character and innovation.", "fa-star-half-stroke")
    ], "Subscribe to Newsletter", "/contact"),

    "community/volunteer.html": ("Volunteer & Giving", "Community Service", "Partnering for Social Impact", "Empowering parents, alumni, and local community members to volunteer in campus gardens, mentorship programs, and service drives.", [
        ("Community Garden Initiative", "Help tend our organic campus farm providing food for local shelters.", "fa-hand-holding-heart"),
        ("Guest Lecture Series", "Share your industry expertise with eager upper-school students.", "fa-chalkboard-user"),
        ("Annual Giving Campaign", "Supporting student scholarships and university research grants.", "fa-heart")
    ], "Get Involved Today", "/contact")
}


template_html_format = """{% extends "base.html" %}

{% block title %}__TITLE__ — Excellence Academy{% endblock %}

{% block content %}
<section class="section-padding" style="padding-top: 10rem; min-height: 80vh;">
    <div class="container">
        <div class="section-header text-center">
            <span class="section-subtitle">__SUBTITLE__</span>
            <h2 class="section-title">__HEADING__</h2>
            <p class="section-description">
                __DESCRIPTION__
            </p>
        </div>

        <!-- Component Grid -->
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2rem; margin-top: 3.5rem;">
            __CARDS_HTML__
        </div>

        <!-- Bottom CTA -->
        <div class="text-center" style="margin-top: 4rem;">
            <a href="__CTA_URL__" class="btn btn-primary btn-lg btn-glow">
                <span>__CTA_TEXT__</span>
                <i class="fa-solid fa-arrow-right"></i>
            </a>
        </div>
    </div>
</section>
{% endblock %}
"""

card_format = """
            <div class="glass-card scroll-reveal" style="padding: 2.25rem; display: flex; flex-direction: column;">
                <div style="width: 52px; height: 52px; background: rgba(10, 25, 47, 0.05); color: var(--accent-primary); border-radius: var(--radius-md); display: flex; align-items: center; justify-content: center; font-size: 1.4rem; margin-bottom: 1.25rem;">
                    <i class="fa-solid __ICON__"></i>
                </div>
                <h3 style="font-size: 1.35rem; font-weight: 700; margin-bottom: 0.75rem; color: var(--text-primary);">__CARD_TITLE__</h3>
                <p style="font-size: 0.95rem; color: var(--text-secondary); line-height: 1.6; margin-top: auto;">__CARD_DESC__</p>
            </div>"""

for filepath, (title, subtitle, heading, description, cards, cta_text, cta_url) in templates.items():
    full_path = os.path.join("templates", filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)

    cards_html = ""
    for card_title, card_desc, icon in cards:
        c_str = card_format.replace("__ICON__", icon).replace("__CARD_TITLE__", card_title).replace("__CARD_DESC__", card_desc)
        cards_html += c_str

    content = template_html_format \
        .replace("__TITLE__", title) \
        .replace("__SUBTITLE__", subtitle) \
        .replace("__HEADING__", heading) \
        .replace("__DESCRIPTION__", description) \
        .replace("__CARDS_HTML__", cards_html) \
        .replace("__CTA_TEXT__", cta_text) \
        .replace("__CTA_URL__", cta_url)

    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print(f"[Success] Generated {len(templates)} mega-menu page templates successfully!")
