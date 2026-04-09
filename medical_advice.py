def get_advice(disease):
    
    advice_data = {

        "Dengue": {
            "precautions": [
                "Avoid mosquito bites using repellents and nets",
                "Take complete bed rest",
                "Monitor platelet count regularly",
                "Avoid self-medication"
            ],
            "diet": [
                "Drink plenty of fluids (water, ORS, coconut water)",
                "Papaya leaf juice",
                "Pomegranate and citrus fruits",
                "Light meals like soup and khichdi"
            ],
            "medication": [
                "Paracetamol (only if prescribed)",
                "Avoid aspirin",
                "Consult doctor immediately"
            ]
        },

        "Malaria": {
            "precautions": [
                "Avoid mosquito-prone areas",
                "Use mosquito nets",
                "Complete full medication course"
            ],
            "diet": [
                "Drink fluids",
                "Eat light and nutritious food",
                "Include fruits and vegetables"
            ],
            "medication": [
                "Antimalarial drugs (doctor prescribed)"
            ]
        },

        "Typhoid": {
            "precautions": [
                "Maintain hygiene",
                "Avoid outside food",
                "Drink boiled water"
            ],
            "diet": [
                "Soft foods (rice, boiled vegetables)",
                "Plenty of fluids",
                "Avoid spicy and oily food"
            ],
            "medication": [
                "Antibiotics (doctor prescribed)"
            ]
        },

        "COVID-19": {
            "precautions": [
                "Isolate yourself",
                "Wear mask",
                "Monitor oxygen levels",
                "Get tested if symptoms worsen"
            ],
            "diet": [
                "Warm fluids",
                "Protein-rich food",
                "Vitamin C foods"
            ],
            "medication": [
                "Paracetamol",
                "Consult doctor if severe"
            ]
        },

        "Flu": {
            "precautions": [
                "Take rest",
                "Avoid cold exposure",
                "Maintain hygiene"
            ],
            "diet": [
                "Warm fluids",
                "Vitamin C fruits",
                "Soup"
            ],
            "medication": [
                "Paracetamol",
                "Cough syrup"
            ]
        },

        "Common Cold": {
            "precautions": [
                "Keep body warm",
                "Avoid cold drinks",
                "Wash hands frequently"
            ],
            "diet": [
                "Warm tea with honey",
                "Soup",
                "Ginger drinks"
            ],
            "medication": [
                "Cold tablets",
                "Steam inhalation"
            ]
        },

        "Gastritis": {
            "precautions": [
                "Avoid spicy and oily food",
                "Eat on time",
                "Reduce stress"
            ],
            "diet": [
                "Banana, rice, curd",
                "Soft foods",
                "Avoid caffeine"
            ],
            "medication": [
                "Antacids",
                "Doctor consultation if persistent"
            ]
        },

        "Food Poisoning": {
            "precautions": [
                "Stay hydrated",
                "Avoid outside food",
                "Maintain hygiene"
            ],
            "diet": [
                "ORS solution",
                "Rice and banana",
                "Light food"
            ],
            "medication": [
                "ORS packets",
                "Doctor consultation if severe"
            ]
        },

        "Asthma": {
            "precautions": [
                "Avoid dust and allergens",
                "Use mask in polluted areas",
                "Keep inhaler ready"
            ],
            "diet": [
                "Warm fluids",
                "Avoid cold foods"
            ],
            "medication": [
                "Inhaler",
                "Bronchodilators (doctor prescribed)"
            ]
        },

        "Diabetes": {
            "precautions": [
                "Monitor blood sugar",
                "Exercise daily",
                "Avoid sugary food"
            ],
            "diet": [
                "Low sugar diet",
                "Whole grains",
                "Vegetables"
            ],
            "medication": [
                "Insulin / tablets"
            ]
        },

        "Hypertension": {
            "precautions": [
                "Reduce stress",
                "Avoid salty food",
                "Exercise regularly"
            ],
            "diet": [
                "Low sodium diet",
                "Fruits and vegetables",
                "Avoid junk food"
            ],
            "medication": [
                "BP tablets"
            ]
        },

        "Migraine": {
            "precautions": [
                "Avoid loud noise",
                "Get proper sleep",
                "Reduce screen time"
            ],
            "diet": [
                "Stay hydrated",
                "Avoid caffeine",
                "Balanced meals"
            ],
            "medication": [
                "Pain relievers",
                "Doctor consultation"
            ]
        },

        "General Infection": {
            "precautions": [
                "Take rest",
                "Maintain hygiene",
                "Avoid stress"
            ],
            "diet": [
                "Balanced diet",
                "Fruits and vegetables",
                "Plenty of fluids"
            ],
            "medication": [
                "Consult doctor if symptoms persist"
            ]
        }
    }

    return advice_data.get(disease, advice_data["General Infection"])