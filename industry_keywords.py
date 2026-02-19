PRIORITY_PHRASES = {
    "Real_Estate": [
        "real estate", "realtor", "property management", "commercial leasing", "mortgage",
        "title company", "housing", "estate agent", "brokerage", "construction",
        "architect", "interior design", "contractor", "landlord", "wholesaling",
        "property development", "real estate investment", "building maintenance",
        "offices of real estate agents", "property broker", "real estate appraisal",
        "escrow services", "home inspection", "commercial real estate", "real estate investment trust", "office leasing",
        "realty", "estate", "homes", "properties", "builder", "developer", "title"
    ],
    "Healthcare": [
        "medical", "clinic", "hospital", "patient", "telehealth", "pharmacy", "doctor",
        "nursing", "physician", "radiology", "surgery", "biotech", "mental health",
        "rehab", "dentist", "dental", "orthopedic", "healthcare", "medtech",
        "biopolymers", "biotechnology", "medical devices", "pharmaceuticals", "healthcare specialists",
        "health insurance", "veterinary", "optometry", "chiropractic", "lab testing",
        "telehealth expiration", "hospital margins", "uninsured patients",
        "ortho", "medi", "therapy", "care", "wellness"
    ],
    "Logistics": [
        "freight", "trucking", "supply chain", "logistics", "shipping", "cargo",
        "dispatch", "transport", "courier", "warehouse", "3pl", "fleet", "aviation",
        "maritime", "delivery service", "mover", "marine transportation", "ground transportation",
        "transportation infrastructure", "energy supply distribution",
        "trucking capacity", "freight hikes", "supply chain resilience", "IIoT",
        "delivery", "supply"
    ],
    "Fintech": [
        "crypto", "bank", "wealth", "fintech", "payment", "insurance", "investment",
        "credit", "lending", "tax", "audit", "financial", "accounting", "cpa",
        "bookkeeping", "asset management", "venture capital",
        "financial services", "crypto regulation", "insurtech funding", "AI fraud detection",
        "finance"
    ],
    "Automotive": [
        "dealership", "auto repair", "car rental", "fleet", "mechanic", "auto body",
        "automotive", "vehicle", "motors", "dealers", "collision center",
        "autonomous vehicles", "automobiles", "vehicles parts",
        "EV production", "AI in vehicles", "supply chain reconfiguration",
        "auto", "car"
    ],
    "Education": [
        "university", "school", "tuition", "elearning", "college", "academy",
        "training", "institute", "educational services", "education training",
        "edtech", "learning", "campus", "schools",
        "edtech funding", "international enrollment drops", "workforce challenges"
    ],
    "Legal": [
        "law", "attorney", "legal", "litigation", "compliance", "notary",
        "regulatory", "esg", "court", "legal services", "law firms", "attorneys", 
        "legal advice", "court representation",
        "regulatory compliance", "crypto frameworks", "ESG reporting"
    ],
    "Manufacturing": [
        "manufacturing", "factory", "machinery", "production", "industrial",
        "fabrication", "engineering", "lumber", "chemical", "electrical", "scientific",
        "industrial production", "factories", "raw material processing","chemical plants",
        "railroad manufacture", "plywood", "millwork", "wood panel", "wood product manufacturing",
        "electrical equipment", "wiring supplies", "trade uncertainty", "input cost hikes", "labor gaps", 
        "sustainability mandates"
    ],
    "E-commerce": [
        "online retail", "dropshipping", "marketplace", "consumer goods",
        "fashion", "direct to consumer", "ecommerce", "shop", "store",
        "digital marketplaces","global tariffs", "fulfillment pressures", "international compliance"
    ],
    "Travel": [
        "tourism", "hotel", "booking", "hospitality", "airline", "travel",
        "leisure", "catering", "event",
        "hotels", "booking agencies", "event planning",
        "restaurants","travel leisure", "transportation services",
        "hospitality recovery", "green travel", "energy access issues"
    ],
    "Media": [
        "advertising", "marketing", "video", "news", "publishing", "entertainment",
        "broadcast", "content", "agency", "digital media", "creative",
        "video production", "publishing", "media",
        "commercial photography", "digital imaging", "photo simulations",
        "content burnout", "attention crisis", "brand consistency"
    ],
    "IT_Software": [
        "software", "saas", "cloud", "cybersecurity", "it", "development",
        "artificial intelligence", "app", "tech", "consulting", "ai", "data","solutions",
        "software development", "cloud computing", "it consulting", "app development", 
        "tech support","computer network security", "it infrastructure", "it security", 
        "internet","semiconductors", "electronics hardware", "web development", 
        "data analytics", "blockchain services", "devops", "hosting services",
        "AI resilience", "cloud migration", "skills gaps"
    ]
}

# Fallback Map (Standard Keywords)
INDUSTRY_MAP = {k: v for k, v in PRIORITY_PHRASES.items()}

CONTENT_DB = {
    "Healthcare": {
        "1-10": {"pain": "patient no-shows & admin burnout", "sol": "AI Voice Receptionist", "val": "automate scheduling & save 15hrs/week"},
        "11-50": {"pain": "fragmented patient records", "sol": "Interoperability Layer", "val": "unify data instantly"},
        "51+": {"pain": "HIPAA compliance audits", "sol": "Auto-Compliance Monitor", "val": "ensure 100% audit readiness"}
    },
    "Real_Estate": {
        "1-10": {"pain": "losing leads while on tour", "sol": "AI Lead Capture Bot", "val": "engage leads 24/7 automatically"},
        "11-50": {"pain": "maintenance ticket chaos", "sol": "Automated Tenant Portal", "val": "reduce ticket resolution time by 40%"},
        "51+": {"pain": "portfolio vacancy rates", "sol": "Predictive Occupancy AI", "val": "maximize rental yield"}
    },
    "Logistics": {
        "1-10": {"pain": "rising fuel costs", "sol": "Smart Route Planner", "val": "cut fuel spend by 20%"},
        "11-50": {"pain": "driver churn", "sol": "Driver Retention AI", "val": "optimize shifts & reduce turnover"},
        "51+": {"pain": "blindspots in supply chain", "sol": "Digital Twin Tech", "val": "predict disruptions before they happen"}
    },
    "IT_Software": {
        "1-10": {"pain": "slow feature delivery", "sol": "AI Coding Assistant", "val": "speed up dev cycles by 2x"},
        "11-50": {"pain": "growing technical debt", "sol": "Automated Refactoring", "val": "reduce maintenance overhead"},
        "51+": {"pain": "enterprise security risks", "sol": "Zero-Trust Architecture", "val": "automate threat blocking"}
    },
    "Fintech": {
        "1-10": {"pain": "manual KYC delays", "sol": "Instant ID Verification", "val": "onboard users in seconds"},
        "11-50": {"pain": "legacy API integration", "sol": "Modern API Wrapper", "val": "connect systems instantly"},
        "51+": {"pain": "sophisticated fraud attacks", "sol": "Real-Time Anomaly Detection", "val": "prevent fraud losses"}
    },
    "E-commerce": {
        "1-10": {"pain": "wasted ad budget", "sol": "AI Ad Spend Optimizer", "val": "stop wasting budget & boost ROAS"},
        "11-50": {"pain": "inventory stockouts", "sol": "Demand Forecasting AI", "val": "prevent lost sales"},
        "51+": {"pain": "platform scalability", "sol": "Headless Commerce Platform", "val": "scale globally with ease"}
    },
    "Education": {
        "1-10": {"pain": "low student engagement", "sol": "Gamified Learning Modules", "val": "boost course completion rates"},
        "11-50": {"pain": "grading overload", "sol": "AI Grading Assistant", "val": "free up 40% of faculty time"},
        "51+": {"pain": "campus data security", "sol": "Unified Student Data Shield", "val": "protect sensitive records"}
    },
    "Travel": {
        "1-10": {"pain": "empty off-season bookings", "sol": "Dynamic Pricing Engine", "val": "maximize occupancy"},
        "11-50": {"pain": "24/7 guest queries", "sol": "AI Concierge Chatbot", "val": "automate guest support"},
        "51+": {"pain": "operational energy costs", "sol": "Smart Energy Management", "val": "reduce utility costs by 15%"}
    },
    "Automotive": {
        "1-10": {"pain": "missed service appointments", "sol": "Automated Booking System", "val": "fill service bays automatically"},
        "11-50": {"pain": "parts inventory errors", "sol": "Just-in-Time Inventory AI", "val": "reduce holding costs"},
        "51+": {"pain": "dealer data silos", "sol": "Unified Dealer CRM", "val": "track fleet sales centrally"}
    },
    "Media": {
        "1-10": {"pain": "content production burnout", "sol": "GenAI Content Studio", "val": "produce 10x more assets"},
        "11-50": {"pain": "demonstrating ROI to clients", "sol": "Real-Time Analytics Dashboard", "val": "automate client reporting"},
        "51+": {"pain": "brand consistency issues", "sol": "AI Brand Governance Tool", "val": "ensure global brand safety"}
    },
    "Legal": {
        "1-10": {"pain": "non-billable admin work", "sol": "Legal Doc Automation", "val": "focus on billable work"},
        "11-50": {"pain": "slow discovery processes", "sol": "AI eDiscovery Tool", "val": "review documents 5x faster"},
        "51+": {"pain": "regulatory compliance risks", "sol": "RegTech Monitoring System", "val": "avoid costly fines"}
    },
    "Manufacturing": {
        "1-10": {"pain": "slow quoting processes", "sol": "Instant Quote Generator", "val": "win more bids faster"},
        "11-50": {"pain": "unplanned machine downtime", "sol": "IoT Predictive Maintenance", "val": "eliminate production stops"},
        "51+": {"pain": "supply chain resilience", "sol": "Global Supplier AI", "val": "diversify sourcing risks"}
    },
    "General": {
        "1-10": {"pain": "manual repetitive tasks", "sol": "Workflow Automation", "val": "save 10+ hours a week"},
        "11-50": {"pain": "disconnected systems", "sol": "Centralized Data Hub", "val": "get a single source of truth"},
        "51+": {"pain": "operational inefficiencies", "sol": "Enterprise AI Agents", "val": "optimize at scale"}
    }
}