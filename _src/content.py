"""Site content. Edit text here, then run:  python3 _src/build.py"""

SITE = {
    "name": "Capital Group Lesotho",
    "legal": "Capital Group of Companies Lesotho",
    "url": "https://capitalgroupls.net",
    "email": "wisdom.adjah@capitalgroupls.com",
    "whatsapp": "233246403570",
    "whatsapp_display": "+233 24 640 3570",
    "tagline": "Enterprise IT infrastructure, cloud and managed services.",
    # Optional: Cloudflare Turnstile site key. Leave empty to disable the widget.
    "turnstile_sitekey": "",
}

ICONS = {
    "dc": '<rect x="3" y="3" width="18" height="6" rx="1.5"/><rect x="3" y="15" width="18" height="6" rx="1.5"/><path d="M7 6h.01M7 18h.01"/>',
    "cloud": '<path d="M7 18a4 4 0 0 1-1-7.9A5 5 0 0 1 15 8a4.5 4.5 0 0 1 1 8.9"/><path d="M7 18h9"/>',
    "virt": '<rect x="4" y="4" width="7" height="7" rx="1.2"/><rect x="13" y="4" width="7" height="7" rx="1.2"/><rect x="4" y="13" width="7" height="7" rx="1.2"/><rect x="13" y="13" width="7" height="7" rx="1.2"/>',
    "net": '<circle cx="5" cy="12" r="2.2"/><circle cx="19" cy="5" r="2.2"/><circle cx="19" cy="19" r="2.2"/><path d="M7 12h6M13 12l4-5.5M13 12l4 5.5"/>',
    "device": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/>',
    "storage": '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>',
    "power": '<path d="M13 2 4 14h6l-1 8 9-12h-6l1-8z"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.4 8.4 8 9 4.6-.6 8-4 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
    "code": '<path d="M8 9 4 12l4 3M16 9l4 3-4 3M13 6l-2 12"/>',
    "chart": '<path d="M4 19V9M10 19V5M16 19v-7M22 19H2"/>',
    "tool": '<path d="M14.7 6.3a4 4 0 0 0 5 5L22 14l-8 8-2.3-2.3a4 4 0 0 0-5-5L2 10l8-8 2.3 2.3a4 4 0 0 0 2.4 2z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "gov": '<path d="M3 21h18M5 21V10M19 21V10M9 21V10M15 21V10M2 10l10-6 10 6"/>',
    "bank": '<rect x="3" y="7" width="18" height="12" rx="2"/><path d="M3 11h18M7 15h3"/>',
    "bolt": '<path d="M13 2 4 14h6l-1 8 9-12h-6l1-8z"/>',
    "mine": '<path d="M3 21 12 4l9 17z"/><path d="M8 14h8"/>',
    "edu": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/>',
    "shop": '<path d="M4 9h16l-1 11H5z"/><path d="M8 9V6a4 4 0 0 1 8 0v3"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
    "wa": None,
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    "pin": '<path d="M12 21s-7-6.1-7-11a7 7 0 0 1 14 0c0 4.9-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
}

SERVICES = [
    dict(id="data-centre", icon="dc", title="Data Centre Infrastructure",
         summary="Facilities engineered layer by layer, from the floor to the firewall, so uptime is designed in.",
         groups=[
             ("Physical infrastructure", [
                 "Fire detection and suppression",
                 "Access control: biometric, facial recognition and card",
                 "IP CCTV and environmental monitoring",
                 "Raised floors and ceilings",
                 "Structured cabling, fibre and copper"]),
             ("Active equipment", [
                 "Enterprise servers and storage: NAS, SAN, block, file and object",
                 "Disk and tape backup, deduplication and VTL",
                 "Core routing, switching and load balancing",
                 "Next-generation firewalls and IPS, built on zero-trust principles",
                 "UPS, voltage regulation, intelligent PDUs and precision cooling"]),
             ("Professional services", [
                 "Server consolidation on Hyper-V and VMware vSphere",
                 "Private and hybrid cloud design",
                 "Storage optimisation, replication and disaster recovery",
                 "Exchange, SharePoint and Active Directory design",
                 "Desktop and application virtualisation: Citrix and VMware Horizon"]),
         ]),
    dict(id="cloud", icon="cloud", title="Cloud Services",
         summary="Plan, migrate and run public, private and hybrid cloud, with costs kept in view.",
         groups=[
             ("Platforms", [
                 "Microsoft Azure: VMs, Azure Virtual Desktop, Azure SQL",
                 "Amazon Web Services: hosting, storage and migration",
                 "Google Cloud Platform: infrastructure and workloads"]),
             ("Services", [
                 "Migration strategy: lift-and-shift or hybrid",
                 "Cloud backup and disaster recovery",
                 "Cost-optimisation reviews",
                 "Ongoing management and support"]),
         ]),
    dict(id="virtualisation", icon="virt", title="Virtualisation & Enterprise Apps",
         summary="Modernise the core platforms your business runs on, on-premises or in Microsoft 365.",
         groups=[
             ("Microsoft", [
                 "Exchange Server and Exchange Online",
                 "SharePoint Server and SharePoint Online",
                 "SQL Server and cloud databases",
                 "Hyper-V, Remote Desktop Services and Azure Virtual Desktop"]),
             ("VMware and cloud", [
                 "vSphere, vCenter and Horizon VDI",
                 "Private and hybrid cloud platforms",
                 "Orchestration and automation"]),
         ]),
    dict(id="networking", icon="net", title="Networking & Connectivity",
         summary="LAN design, installation and certification, extending to WAN and multi-site links.",
         groups=[
             ("Scope", [
                 "Wired and Wi-Fi network design",
                 "Structured cabling, labelled, tested and certified",
                 "Routers, switches and load balancers",
                 "Next-generation firewalls and intrusion prevention",
                 "Zero-trust network security"]),
         ]),
    dict(id="devices", icon="device", title="End-User Devices",
         summary="Selection, rollout and upkeep of the devices your people use every day.",
         groups=[
             ("Scope", [
                 "Business desktops and notebooks",
                 "HP and Dell workstations",
                 "Tablets and mobile computing",
                 "Microsoft 365 setup with Exchange Online and SharePoint Online"]),
         ]),
    dict(id="storage", icon="storage", title="Server & Storage",
         summary="From pre-sales sizing through installation, configuration and maintenance.",
         groups=[
             ("Storage", [
                 "NAS: NFS, SMB/CIFS, HTTP, WebDAV, FTP",
                 "SAN: iSCSI, Fibre Channel, FCoE",
                 "Disk backup with deduplication; tape backup"]),
             ("Integration", [
                 "Replication and disaster recovery",
                 "Storage for virtualised and cloud environments",
                 "Storage for SQL Server and Exchange"]),
         ]),
    dict(id="power-cooling", icon="power", title="Power & Precision Cooling",
         summary="Clean power and controlled temperatures for comms rooms, server rooms and data centres.",
         groups=[
             ("Scope", [
                 "Energy-efficient power design and installation",
                 "Generator partnerships for complete turnkey supply",
                 "In-row, in-room and floor-standing precision cooling",
                 "Specialist partners for refrigeration piping and installation"]),
         ]),
    dict(id="security", icon="shield", title="Alarms & CCTV",
         summary="Intruder alarms, cameras and control rooms for business premises and homes.",
         groups=[
             ("Scope", [
                 "Wired or wireless intruder alarms with mobile and security-company alerts",
                 "Wired and wireless CCTV",
                 "Control room design and fit-out",
                 "Network video recording with local and remote viewing"]),
         ]),
    dict(id="software", icon="code", title="Software Development",
         summary="Mobile, web and desktop applications built around how your business actually works.",
         groups=[
             ("Build", [
                 "Native and cross-platform mobile apps",
                 "Fleet management and tracking systems",
                 "Web and desktop applications, including point-of-sale",
                 "SMS and messaging gateways"]),
             ("Run", [
                 "Web hosting and domain registration",
                 "Support tiers: 1-hour critical, 2-hour medium, 4-hour low priority"]),
         ]),
    dict(id="consultancy", icon="chart", title="IT Consultancy",
         summary="Structured business analysis before any recommendation, then iterative delivery.",
         groups=[
             ("Approach", [
                 "Assess strengths, gaps and opportunities",
                 "Requirements analysis and solution design",
                 "Implementation, testing and continuous improvement"]),
         ]),
    dict(id="sales-repairs", icon="tool", title="Sales & Repairs",
         summary="Hardware supply and repair, backed by a multi-platform technical team and spares stock.",
         groups=[
             ("Equipment", [
                 "Desktops, laptops, servers and printers",
                 "Routers, switches, monitors and peripherals",
                 "Smartphones and tablets"]),
             ("Team", [
                 "Microsoft, Linux, UNIX and Cisco experience",
                 "Dell, HP and IBM hardware expertise",
                 "Regular technician training and a stocked spares inventory"]),
         ]),
    dict(id="managed-it", icon="clock", title="Managed IT & Maintenance",
         summary="On-site support and break/fix cover with monthly SLA reporting.",
         groups=[
             ("On-site support", [
                 "Certified technicians at your premises",
                 "Installs, upgrades, relocations and patching",
                 "Monthly reports: SLA performance, root cause and trends"]),
             ("Break/fix", [
                 "24/7/365 cover options",
                 "Vendor and customer-owned equipment, in and out of warranty",
                 "Requests by email; on-site fixes with spares-pool options",
                 "Image reload and data transfer for failed units"]),
         ]),
]

SLA = [
    ("p1", "Emergency call-out", "Within 1 hour", "Within 4 hours"),
    ("p2", "Standard call-out", "1–2 hours", "Within 3 hours"),
    ("p3", "Low-priority incident", "2–4 hours", "Within 7 hours"),
    ("p4", "Quarterly maintenance and review", "End of quarter", "Within 3 days"),
]

DELIVERY = [
    ("Project management", "Infrastructure projects delivered across several African countries, on time, in full and to a clear quality standard."),
    ("Training", "Internationally certified trainers hand over the operational knowledge your team needs to get full value from what we install."),
    ("Ongoing service", "We stay close to how your operations change, and adjust support as your needs grow."),
]

INDUSTRIES = [
    dict(id="public-sector", icon="gov", title="Public Sector & Government",
         text="Revenue, judiciary and land administration systems that citizens depend on.",
         projects=["Lands Commission", "Office Togolais des Recettes", "Ghana Judiciary Service"]),
    dict(id="financial", icon="bank", title="Financial Services",
         text="Resilient banking infrastructure with replication and continuity built in.",
         projects=["Sierra Leone Commercial Bank", "Ecobank"]),
    dict(id="energy", icon="bolt", title="Energy & Utilities",
         text="Virtualised data centres for national electricity, gas and petroleum bodies.",
         projects=["Lesotho Electricity Company", "Volta River Authority", "Ghana National Petroleum Corporation (GNPC)", "Ghana Gas Company"]),
    dict(id="mining", icon="mine", title="Mining",
         text="Enterprise virtualisation with production and disaster-recovery sites.",
         projects=["AngloGold Ashanti"]),
    dict(id="education", icon="edu", title="Education & Public Administration",
         text="Secure, resilient platforms replacing manual processes for scholarship and manpower programmes.",
         projects=["National Manpower Development Secretariat"]),
    dict(id="retail", icon="shop", title="Retail & SMMEs",
         text="Right-sized infrastructure, point-of-sale systems and dependable support.",
         projects=["Spintex Chemist"]),
]

PROJECTS = [
    dict(client="Lesotho Electricity Company", country="Lesotho", date="", sector="Energy & Utilities",
         text="Consolidated physical servers onto a clustered virtual platform for messaging, database and directory services, cutting power, cooling and management costs."),
    dict(client="National Manpower Development Secretariat", country="Lesotho", date="", sector="Education & Public Admin",
         text="Designed and deployed the full infrastructure behind the SSMAS student scholarship system, replacing manual data entry with a secure, resilient platform."),
    dict(client="Lands Commission", country="Ghana", date="Nov 2018", sector="Public Sector",
         text="Architected, designed and implemented Microsoft Exchange Server."),
    dict(client="Office Togolais des Recettes", country="Togo", date="Feb 2018", sector="Public Sector",
         text="Storage and hyper-converged infrastructure for the national tax collection system, with a resilient network backbone and security layer."),
    dict(client="Sierra Leone Commercial Bank", country="Sierra Leone", date="Nov–Dec 2017", sector="Financial Services",
         text="Infrastructure for a card management system: Linux clusters for Oracle, a hyper-converged platform and cross-site replication."),
    dict(client="AngloGold Ashanti", country="Ghana", date="", sector="Mining",
         text="Physical-to-virtual migration onto a VMware cluster across production and DR sites, with automated cross-site replication."),
    dict(client="Ecobank", country="Ghana & UK", date="", sector="Financial Services",
         text="Enterprise storage and virtual-infrastructure memory upgrades to remove downtime and support business continuity."),
    dict(client="Ghana Judiciary Service", country="Ghana", date="", sector="Public Sector",
         text="Converged, virtualised production and DR data centre running a nationwide case-management application."),
    dict(client="Ghana National Petroleum Corporation (GNPC)", country="Ghana", date="", sector="Energy & Utilities",
         text="Virtualised data centre and high-availability storage hosting national petroleum data."),
    dict(client="Volta River Authority", country="Ghana", date="", sector="Energy & Utilities",
         text="Blade server and storage infrastructure hosting major operational workloads."),
    dict(client="Ghana Gas Company", country="Ghana", date="", sector="Energy & Utilities",
         text="Exchange Server migration with an Active Directory upgrade on a virtualised platform."),
    dict(client="Spintex Chemist", country="Ghana", date="", sector="Retail & SMMEs",
         text="Ongoing support for Dell servers, desktops, laptops, printers, UPS units and scanners, plus LAN and surveillance."),
]

VALUES = [
    ("Reliability", "Solutions and support you can depend on."),
    ("Integrity", "Open, honest dealings in every engagement."),
    ("Quality", "High standards of workmanship, without shortcuts."),
    ("Client focus", "Designs built around your real needs."),
    ("Innovation", "Skills and offerings that keep pace with technology."),
    ("Accountability", "On-time, in-full delivery and clear reporting."),
]

WHY = [
    ("One provider, the full stack", "Data centre, multi-cloud, networks and end-user support under one contract and one point of contact."),
    ("Qualified engineers", "A certified technical team that advises clearly and fixes problems fast."),
    ("Proven delivery", "Complex infrastructure and virtualisation projects for government, banking and utilities across five countries."),
    ("Published SLAs", "Response and resolution targets in writing, reported monthly."),
]

PARTNERS = [("Dell", "dell.svg"), ("HP", "hp.svg"), ("IBM", "ibm.svg"), ("Fujitsu", "fujitsu.svg"), ("Lenovo", "lenovo.svg"),
            ("Toshiba", "toshiba.svg"), ("Microsoft", "microsoft.svg"), ("Cisco", "cisco.svg"), ("VMware", "vmware.svg"),
            ("Red Hat", "redhat.svg"), ("Nutanix", "nutanix.svg"), ("Veeam", "veeam.svg"), ("APC", "apc.svg"),
            ("Vertiv", "vertiv.svg"), ("Kaspersky", "kaspersky.svg"), ("Symantec", "symantec.svg"), ("Zebra", "zebra.svg"),
            ("GFI", "gfi.jpg"), ("Canon", "canon.svg")]

ENQUIRY_AREAS = [
    ("Data centre & servers", ["Design a new server room or data centre", "Upgrade servers, storage or backup", "Plan disaster recovery"]),
    ("Cloud & Microsoft 365", ["Move email and files to Microsoft 365", "Migrate workloads to the cloud", "Review cloud backup and running costs"]),
    ("Networking & Wi-Fi", ["Improve office Wi-Fi coverage", "Connect multiple sites", "Install or upgrade structured cabling"]),
    ("Security & CCTV", ["Review network and endpoint security", "Install CCTV or access control", "Upgrade firewall protection"]),
    ("Software & apps", ["Build a website or customer portal", "Develop a custom business application", "Automate a manual process"]),
    ("Devices & IT support", ["Supply or upgrade business devices", "Arrange ongoing IT support", "Repair or maintain equipment"]),
    ("Power & cooling", ["Plan UPS and power protection", "Improve server-room cooling", "Review power and cooling capacity"]),
    ("Not sure yet", ["Assess our current IT setup", "Talk through goals with a consultant"]),
]
