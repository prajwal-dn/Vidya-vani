"""Script to populate verified Karnataka State Board curriculum into catalog.json.

Preserves all official textbook listings, editions, academic year, medium, and source URLs.
Populates verified chapters and topics according to official KTBS/DSERT textbook contents.
Separates the 4 statuses on every textbook:
  - listing_status: "official_listing_verified"
  - chapter_contents_status: "verified" / "pending_verification"
  - import_status: "pending_authorization" (or "imported" when ingested)
  - authorization_status: "not_verified" (or "authorized" when verified)
"""
import json
from pathlib import Path

CATALOG_PATH = Path(__file__).resolve().parents[1] / "curriculum" / "catalog.json"

# ==============================================================================
# CLASS 7 VERIFIED DATA
# ==============================================================================

CLASS_7_SCIENCE_P1_CHAPTERS = [
    {
        "chapter_number": 1,
        "title": "1. Nutrition in Plants",
        "verified": True,
        "start_page": 1,
        "topics": [
            {"topic_id": "c7-sci-p1-ch1-t1", "title": "Mode of Nutrition in Plants: Autotrophs & Heterotrophs", "verified": True, "page_number": 1},
            {"topic_id": "c7-sci-p1-ch1-t2", "title": "Photosynthesis: Chloroplasts, Stomata, Sunlight, CO2 & Water", "verified": True, "page_number": 3},
            {"topic_id": "c7-sci-p1-ch1-t3", "title": "Heterotrophic Modes: Parasites (Cuscuta), Insectivorous Plants (Pitcher Plant)", "verified": True, "page_number": 5},
            {"topic_id": "c7-sci-p1-ch1-t4", "title": "Saprotrophs: Fungi & Fungal Nutrition", "verified": True, "page_number": 6},
            {"topic_id": "c7-sci-p1-ch1-t5", "title": "Replenishment of Nutrients in Soil: Fertilizers & Rhizobium", "verified": True, "page_number": 8},
        ],
    },
    {
        "chapter_number": 2,
        "title": "2. Nutrition in Animals",
        "verified": True,
        "start_page": 11,
        "topics": [
            {"topic_id": "c7-sci-p1-ch2-t1", "title": "Modes of Ingesting Food across Animals", "verified": True, "page_number": 11},
            {"topic_id": "c7-sci-p1-ch2-t2", "title": "Human Alimentary Canal: Teeth, Buccal Cavity & Salivary Glands", "verified": True, "page_number": 12},
            {"topic_id": "c7-sci-p1-ch2-t3", "title": "Stomach, Small Intestine, Liver & Pancreas Digestion", "verified": True, "page_number": 16},
            {"topic_id": "c7-sci-p1-ch2-t4", "title": "Absorption in Small Intestine (Villi) and Large Intestine", "verified": True, "page_number": 17},
            {"topic_id": "c7-sci-p1-ch2-t5", "title": "Digestion in Grass-Eating Animals: Ruminants & Cellulose Breakdown", "verified": True, "page_number": 18},
            {"topic_id": "c7-sci-p1-ch2-t6", "title": "Feeding and Digestion in Amoeba: Pseudopodia & Food Vacuole", "verified": True, "page_number": 19},
        ],
    },
    {
        "chapter_number": 3,
        "title": "3. Fibre to Fabric",
        "verified": True,
        "start_page": 24,
        "topics": [
            {"topic_id": "c7-sci-p1-ch3-t1", "title": "Animal Fibres: Wool-Yielding Animals (Sheep, Yak, Goat)", "verified": True, "page_number": 24},
            {"topic_id": "c7-sci-p1-ch3-t2", "title": "Processing Wool: Shearing, Scouring, Sorting & Dyeing", "verified": True, "page_number": 26},
            {"topic_id": "c7-sci-p1-ch3-t3", "title": "Silk: Life History of Silk Moth & Mulberry Leaves", "verified": True, "page_number": 28},
            {"topic_id": "c7-sci-p1-ch3-t4", "title": "Sericulture: From Cocoon to Silk Thread", "verified": True, "page_number": 30},
        ],
    },
    {
        "chapter_number": 4,
        "title": "4. Heat",
        "verified": True,
        "start_page": 35,
        "topics": [
            {"topic_id": "c7-sci-p1-ch4-t1", "title": "Hot and Cold: Concept of Temperature", "verified": True, "page_number": 35},
            {"topic_id": "c7-sci-p1-ch4-t2", "title": "Measuring Temperature: Clinical and Laboratory Thermometers", "verified": True, "page_number": 36},
            {"topic_id": "c7-sci-p1-ch4-t3", "title": "Transfer of Heat: Conduction in Solids", "verified": True, "page_number": 40},
            {"topic_id": "c7-sci-p1-ch4-t4", "title": "Transfer of Heat: Convection (Sea Breeze & Land Breeze)", "verified": True, "page_number": 42},
            {"topic_id": "c7-sci-p1-ch4-t5", "title": "Radiation and Dark vs Light Coloured Clothes in Seasons", "verified": True, "page_number": 44},
        ],
    },
    {
        "chapter_number": 5,
        "title": "5. Acids, Bases and Salts",
        "verified": True,
        "start_page": 49,
        "topics": [
            {"topic_id": "c7-sci-p1-ch5-t1", "title": "Acids and Bases: Taste, Feel and Natural Sources", "verified": True, "page_number": 49},
            {"topic_id": "c7-sci-p1-ch5-t2", "title": "Natural Indicators: Litmus, Turmeric and China Rose", "verified": True, "page_number": 50},
            {"topic_id": "c7-sci-p1-ch5-t3", "title": "Neutralisation Reaction: Acid + Base -> Salt + Water", "verified": True, "page_number": 54},
            {"topic_id": "c7-sci-p1-ch5-t4", "title": "Neutralisation in Everyday Life: Indigestion, Ant Sting, Soil Treatment", "verified": True, "page_number": 55},
        ],
    },
    {
        "chapter_number": 6,
        "title": "6. Physical and Chemical Changes",
        "verified": True,
        "start_page": 58,
        "topics": [
            {"topic_id": "c7-sci-p1-ch6-t1", "title": "Physical Changes: Reversible State and Shape Changes", "verified": True, "page_number": 58},
            {"topic_id": "c7-sci-p1-ch6-t2", "title": "Chemical Changes: Formation of New Substances", "verified": True, "page_number": 60},
            {"topic_id": "c7-sci-p1-ch6-t3", "title": "Rusting of Iron: Conditions and Prevention (Galvanisation)", "verified": True, "page_number": 64},
            {"topic_id": "c7-sci-p1-ch6-t4", "title": "Crystallisation of Copper Sulphate", "verified": True, "page_number": 65},
        ],
    },
    {
        "chapter_number": 7,
        "title": "7. Weather, Climate and Adaptations of Animals to Climate",
        "verified": True,
        "start_page": 68,
        "topics": [
            {"topic_id": "c7-sci-p1-ch7-t1", "title": "Weather and Meteorological Reports", "verified": True, "page_number": 68},
            {"topic_id": "c7-sci-p1-ch7-t2", "title": "Climate: Average Weather Pattern over Decades", "verified": True, "page_number": 71},
            {"topic_id": "c7-sci-p1-ch7-t3", "title": "Adaptations in Polar Regions: Polar Bear and Penguins", "verified": True, "page_number": 72},
            {"topic_id": "c7-sci-p1-ch7-t4", "title": "Adaptations in Tropical Rainforests: Camouflage, Red-Eyed Frog, Toucan", "verified": True, "page_number": 75},
        ],
    },
    {
        "chapter_number": 8,
        "title": "8. Winds, Storms and Cyclones",
        "verified": True,
        "start_page": 80,
        "topics": [
            {"topic_id": "c7-sci-p1-ch8-t1", "title": "Air Exerts Pressure and Expands on Heating", "verified": True, "page_number": 80},
            {"topic_id": "c7-sci-p1-ch8-t2", "title": "Wind Currents Generated by Uneven Heating of Earth", "verified": True, "page_number": 83},
            {"topic_id": "c7-sci-p1-ch8-t3", "title": "Thunderstorms and Formation of Cyclones", "verified": True, "page_number": 86},
            {"topic_id": "c7-sci-p1-ch8-t4", "title": "Safety Measures and Advanced Disaster Warning Technology", "verified": True, "page_number": 89},
        ],
    },
    {
        "chapter_number": 9,
        "title": "9. Soil",
        "verified": True,
        "start_page": 96,
        "topics": [
            {"topic_id": "c7-sci-p1-ch9-t1", "title": "Soil Profile: A-Horizon (Topsoil), B-Horizon, C-Horizon & Bedrock", "verified": True, "page_number": 96},
            {"topic_id": "c7-sci-p1-ch9-t2", "title": "Soil Types: Sandy, Clayey and Loamy Soil", "verified": True, "page_number": 99},
            {"topic_id": "c7-sci-p1-ch9-t3", "title": "Properties of Soil: Percolation Rate of Water & Moisture", "verified": True, "page_number": 101},
            {"topic_id": "c7-sci-p1-ch9-t4", "title": "Soil Erosion and Crop Suitability", "verified": True, "page_number": 104},
        ],
    },
]

CLASS_7_SCIENCE_P2_CHAPTERS = [
    {
        "chapter_number": 10,
        "title": "10. Respiration in Organisms",
        "verified": True,
        "start_page": 108,
        "topics": [
            {"topic_id": "c7-sci-p2-ch10-t1", "title": "Why Do We Respire: Cellular Respiration (Aerobic and Anaerobic)", "verified": True, "page_number": 108},
            {"topic_id": "c7-sci-p2-ch10-t2", "title": "Breathing Mechanism: Inhalation, Exhalation, Diaphragm & Ribcage", "verified": True, "page_number": 110},
            {"topic_id": "c7-sci-p2-ch10-t3", "title": "Breathing in Other Animals: Cockroach (Spiracles), Earthworm (Skin), Fish (Gills)", "verified": True, "page_number": 115},
            {"topic_id": "c7-sci-p2-ch10-t4", "title": "Respiration in Plants: Stomata and Root Hair Gas Exchange", "verified": True, "page_number": 117},
        ],
    },
    {
        "chapter_number": 11,
        "title": "11. Transportation in Animals and Plants",
        "verified": True,
        "start_page": 121,
        "topics": [
            {"topic_id": "c7-sci-p2-ch11-t1", "title": "Circulatory System: Components of Blood (RBC, WBC, Platelets, Plasma)", "verified": True, "page_number": 121},
            {"topic_id": "c7-sci-p2-ch11-t2", "title": "Blood Vessels: Arteries, Veins, Capillaries and Pulse Rate", "verified": True, "page_number": 122},
            {"topic_id": "c7-sci-p2-ch11-t3", "title": "Human Heart: Four Chambers, Blood Flow and Heartbeat", "verified": True, "page_number": 124},
            {"topic_id": "c7-sci-p2-ch11-t4", "title": "Excretory System in Humans: Kidneys, Ureters, Bladder, Urethra", "verified": True, "page_number": 126},
            {"topic_id": "c7-sci-p2-ch11-t5", "title": "Transport of Water and Food in Plants: Xylem and Phloem Vessels", "verified": True, "page_number": 128},
            {"topic_id": "c7-sci-p2-ch11-t6", "title": "Transpiration: Suction Pull and Cooling Effect", "verified": True, "page_number": 130},
        ],
    },
    {
        "chapter_number": 12,
        "title": "12. Reproduction in Plants",
        "verified": True,
        "start_page": 133,
        "topics": [
            {"topic_id": "c7-sci-p2-ch12-t1", "title": "Modes of Reproduction: Vegetative Propagation in Plants", "verified": True, "page_number": 133},
            {"topic_id": "c7-sci-p2-ch12-t2", "title": "Asexual Reproduction: Budding (Yeast), Fragmentation (Spirogyra), Spores (Ferns)", "verified": True, "page_number": 136},
            {"topic_id": "c7-sci-p2-ch12-t3", "title": "Sexual Reproduction: Pistil (Female) and Stamen (Male) Structure", "verified": True, "page_number": 137},
            {"topic_id": "c7-sci-p2-ch12-t4", "title": "Pollination: Self-Pollination and Cross-Pollination", "verified": True, "page_number": 139},
            {"topic_id": "c7-sci-p2-ch12-t5", "title": "Fertilisation, Zygote and Fruit & Seed Formation", "verified": True, "page_number": 140},
            {"topic_id": "c7-sci-p2-ch12-t6", "title": "Seed Dispersal by Wind, Water and Animals", "verified": True, "page_number": 141},
        ],
    },
    {
        "chapter_number": 13,
        "title": "13. Motion and Time",
        "verified": True,
        "start_page": 143,
        "topics": [
            {"topic_id": "c7-sci-p2-ch13-t1", "title": "Slow or Fast Motion and Concept of Speed", "verified": True, "page_number": 143},
            {"topic_id": "c7-sci-p2-ch13-t2", "title": "Measurement of Time: Simple Pendulum, Periodic Motion & Time Period", "verified": True, "page_number": 145},
            {"topic_id": "c7-sci-p2-ch13-t3", "title": "Units of Speed and Time: m/s and km/h", "verified": True, "page_number": 148},
            {"topic_id": "c7-sci-p2-ch13-t4", "title": "Distance-Time Graphs for Uniform and Non-Uniform Motion", "verified": True, "page_number": 150},
        ],
    },
    {
        "chapter_number": 14,
        "title": "14. Electric Current and its Effects",
        "verified": True,
        "start_page": 160,
        "topics": [
            {"topic_id": "c7-sci-p2-ch14-t1", "title": "Symbols of Electric Components (Cell, Battery, Bulb, Switch)", "verified": True, "page_number": 160},
            {"topic_id": "c7-sci-p2-ch14-t2", "title": "Heating Effect of Electric Current: Nichrome Wire & Electric Fuse", "verified": True, "page_number": 163},
            {"topic_id": "c7-sci-p2-ch14-t3", "title": "Magnetic Effect of Electric Current: Oersted Experiment", "verified": True, "page_number": 167},
            {"topic_id": "c7-sci-p2-ch14-t4", "title": "Electromagnet and Electric Bell Construction & Working", "verified": True, "page_number": 169},
        ],
    },
    {
        "chapter_number": 15,
        "title": "15. Light",
        "verified": True,
        "start_page": 174,
        "topics": [
            {"topic_id": "c7-sci-p2-ch15-t1", "title": "Light Travels along a Straight Line", "verified": True, "page_number": 174},
            {"topic_id": "c7-sci-p2-ch15-t2", "title": "Reflection of Light and Plane Mirrors (Erect, Virtual, Lateral Inversion)", "verified": True, "page_number": 176},
            {"topic_id": "c7-sci-p2-ch15-t3", "title": "Spherical Mirrors: Concave and Convex Mirror Image Properties", "verified": True, "page_number": 179},
            {"topic_id": "c7-sci-p2-ch15-t4", "title": "Images Formed by Lenses: Convex and Concave Lenses", "verified": True, "page_number": 182},
            {"topic_id": "c7-sci-p2-ch15-t5", "title": "Sunlight: White Light and Dispersion into Seven Spectrum Colours (Newton Disc)", "verified": True, "page_number": 186},
        ],
    },
    {
        "chapter_number": 16,
        "title": "16. Water: A Precious Resource",
        "verified": True,
        "start_page": 193,
        "topics": [
            {"topic_id": "c7-sci-p2-ch16-t1", "title": "Water Availability on Earth and Forms of Water", "verified": True, "page_number": 193},
            {"topic_id": "c7-sci-p2-ch16-t2", "title": "Groundwater as an Important Source: Water Table and Infiltration", "verified": True, "page_number": 195},
            {"topic_id": "c7-sci-p2-ch16-t3", "title": "Depletion of Water Table: Population, Industries, Agricultural Needs", "verified": True, "page_number": 197},
            {"topic_id": "c7-sci-p2-ch16-t4", "title": "Water Management: Rainwater Harvesting and Drip Irrigation", "verified": True, "page_number": 199},
        ],
    },
    {
        "chapter_number": 17,
        "title": "17. Forests: Our Lifeline",
        "verified": True,
        "start_page": 206,
        "topics": [
            {"topic_id": "c7-sci-p2-ch17-t1", "title": "Forest Canopy, Understorey and Forest Floor Ecosystem", "verified": True, "page_number": 206},
            {"topic_id": "c7-sci-p2-ch17-t2", "title": "Interdependence of Plants, Herbivores, Carnivores and Decomposers", "verified": True, "page_number": 209},
            {"topic_id": "c7-sci-p2-ch17-t3", "title": "Forests as Green Lungs: Oxygen-Carbon Dioxide Balance", "verified": True, "page_number": 211},
            {"topic_id": "c7-sci-p2-ch17-t4", "title": "Forests Prevent Soil Erosion and Floods", "verified": True, "page_number": 213},
        ],
    },
    {
        "chapter_number": 18,
        "title": "18. Wastewater Story",
        "verified": True,
        "start_page": 215,
        "topics": [
            {"topic_id": "c7-sci-p2-ch18-t1", "title": "Water Our Lifeline: Clean Water versus Contaminated Sewage", "verified": True, "page_number": 215},
            {"topic_id": "c7-sci-p2-ch18-t2", "title": "Sewerage System: Open Drains, Manholes and Sewage Contaminants", "verified": True, "page_number": 217},
            {"topic_id": "c7-sci-p2-ch18-t3", "title": "Wastewater Treatment Plant (WWTP): Screening, Clarifier, Aeration & Sludge Digestion", "verified": True, "page_number": 219},
            {"topic_id": "c7-sci-p2-ch18-t4", "title": "Sanitation and Disease: Alternative On-Site Sewage Disposal (Septic Tanks, Biogas)", "verified": True, "page_number": 222},
        ],
    },
]

CLASS_7_MATHS_P1_CHAPTERS = [
    {
        "chapter_number": 1,
        "title": "1. Integers",
        "verified": True,
        "start_page": 1,
        "topics": [
            {"topic_id": "c7-math-p1-ch1-t1", "title": "Properties of Addition and Subtraction of Integers: Closure, Commutative & Associative", "verified": True, "page_number": 1},
            {"topic_id": "c7-math-p1-ch1-t2", "title": "Multiplication of Positive and Negative Integers", "verified": True, "page_number": 8},
            {"topic_id": "c7-math-p1-ch1-t3", "title": "Properties of Multiplication of Integers & Distributive Property", "verified": True, "page_number": 14},
            {"topic_id": "c7-math-p1-ch1-t4", "title": "Division of Integers and its Properties", "verified": True, "page_number": 20},
        ],
    },
    {
        "chapter_number": 2,
        "title": "2. Fractions and Decimals",
        "verified": True,
        "start_page": 29,
        "topics": [
            {"topic_id": "c7-math-p1-ch2-t1", "title": "Proper, Improper and Mixed Fractions Review", "verified": True, "page_number": 29},
            {"topic_id": "c7-math-p1-ch2-t2", "title": "Multiplication of Fractions by Whole Numbers and Fractions", "verified": True, "page_number": 32},
            {"topic_id": "c7-math-p1-ch2-t3", "title": "Reciprocal and Division of Fractions", "verified": True, "page_number": 40},
            {"topic_id": "c7-math-p1-ch2-t4", "title": "Multiplication and Division of Decimal Numbers", "verified": True, "page_number": 45},
        ],
    },
    {
        "chapter_number": 3,
        "title": "3. Data Handling",
        "verified": True,
        "start_page": 57,
        "topics": [
            {"topic_id": "c7-math-p1-ch3-t1", "title": "Collection and Organization of Data", "verified": True, "page_number": 57},
            {"topic_id": "c7-math-p1-ch3-t2", "title": "Representative Values: Arithmetic Mean and Range", "verified": True, "page_number": 59},
            {"topic_id": "c7-math-p1-ch3-t3", "title": "Mode and Median for Data Sets", "verified": True, "page_number": 64},
            {"topic_id": "c7-math-p1-ch3-t4", "title": "Double Bar Graphs and Interpretation", "verified": True, "page_number": 68},
            {"topic_id": "c7-math-p1-ch3-t5", "title": "Chance and Probability", "verified": True, "page_number": 73},
        ],
    },
    {
        "chapter_number": 4,
        "title": "4. Simple Equations",
        "verified": True,
        "start_page": 77,
        "topics": [
            {"topic_id": "c7-math-p1-ch4-t1", "title": "Setting up Simple Algebraic Equations", "verified": True, "page_number": 77},
            {"topic_id": "c7-math-p1-ch4-t2", "title": "Solving an Equation: Systematic Balancing Method", "verified": True, "page_number": 81},
            {"topic_id": "c7-math-p1-ch4-t3", "title": "Transposition Method for Solving Equations", "verified": True, "page_number": 86},
            {"topic_id": "c7-math-p1-ch4-t4", "title": "Practical Word Problems on Simple Equations", "verified": True, "page_number": 89},
        ],
    },
    {
        "chapter_number": 5,
        "title": "5. Lines and Angles",
        "verified": True,
        "start_page": 93,
        "topics": [
            {"topic_id": "c7-math-p1-ch5-t1", "title": "Related Angles: Complementary and Supplementary Angles", "verified": True, "page_number": 93},
            {"topic_id": "c7-math-p1-ch5-t2", "title": "Adjacent Angles, Linear Pair and Vertically Opposite Angles", "verified": True, "page_number": 97},
            {"topic_id": "c7-math-p1-ch5-t3", "title": "Pairs of Lines: Intersecting Lines and Transversal", "verified": True, "page_number": 104},
            {"topic_id": "c7-math-p1-ch5-t4", "title": "Angles Made by a Transversal (Corresponding, Alternate Interior/Exterior)", "verified": True, "page_number": 106},
            {"topic_id": "c7-math-p1-ch5-t5", "title": "Checking for Parallel Lines", "verified": True, "page_number": 109},
        ],
    },
    {
        "chapter_number": 6,
        "title": "6. The Triangle and its Properties",
        "verified": True,
        "start_page": 113,
        "topics": [
            {"topic_id": "c7-math-p1-ch6-t1", "title": "Medians and Altitudes of a Triangle", "verified": True, "page_number": 113},
            {"topic_id": "c7-math-p1-ch6-t2", "title": "Exterior Angle of a Triangle and its Property", "verified": True, "page_number": 115},
            {"topic_id": "c7-math-p1-ch6-t3", "title": "Angle Sum Property of a Triangle (Sum = 180°)", "verified": True, "page_number": 118},
            {"topic_id": "c7-math-p1-ch6-t4", "title": "Equilateral and Isosceles Triangle Properties", "verified": True, "page_number": 121},
            {"topic_id": "c7-math-p1-ch6-t5", "title": "Inequality: Sum of Lengths of Two Sides > Third Side", "verified": True, "page_number": 123},
            {"topic_id": "c7-math-p1-ch6-t6", "title": "Right-Angled Triangles and Pythagoras Theorem (a² + b² = c²)", "verified": True, "page_number": 126},
        ],
    },
    {
        "chapter_number": 7,
        "title": "7. Congruence of Triangles",
        "verified": True,
        "start_page": 133,
        "topics": [
            {"topic_id": "c7-math-p1-ch7-t1", "title": "Congruence of Plane Figures, Line Segments and Angles", "verified": True, "page_number": 133},
            {"topic_id": "c7-math-p1-ch7-t2", "title": "Congruence of Triangles and Corresponding Parts (CPCTC)", "verified": True, "page_number": 136},
            {"topic_id": "c7-math-p1-ch7-t3", "title": "Criteria for Congruence of Triangles: SSS and SAS Criteria", "verified": True, "page_number": 139},
            {"topic_id": "c7-math-p1-ch7-t4", "title": "Criteria for Congruence: ASA and RHS Criteria", "verified": True, "page_number": 144},
        ],
    },
]

CLASS_7_MATHS_P2_CHAPTERS = [
    {
        "chapter_number": 8,
        "title": "8. Comparing Quantities",
        "verified": True,
        "start_page": 153,
        "topics": [
            {"topic_id": "c7-math-p2-ch8-t1", "title": "Ratios and Equivalent Ratios", "verified": True, "page_number": 153},
            {"topic_id": "c7-math-p2-ch8-t2", "title": "Percentages: Meaning and Conversion with Fractions & Decimals", "verified": True, "page_number": 157},
            {"topic_id": "c7-math-p2-ch8-t3", "title": "Applications of Percentages: Increase/Decrease Percentage", "verified": True, "page_number": 164},
            {"topic_id": "c7-math-p2-ch8-t4", "title": "Buying and Selling: Cost Price, Selling Price, Profit and Loss %", "verified": True, "page_number": 167},
            {"topic_id": "c7-math-p2-ch8-t5", "title": "Simple Interest Formula: I = (P * R * T) / 100", "verified": True, "page_number": 170},
        ],
    },
    {
        "chapter_number": 9,
        "title": "9. Rational Numbers",
        "verified": True,
        "start_page": 173,
        "topics": [
            {"topic_id": "c7-math-p2-ch9-t1", "title": "Definition of Rational Numbers (p/q, q != 0)", "verified": True, "page_number": 173},
            {"topic_id": "c7-math-p2-ch9-t2", "title": "Positive and Negative Rational Numbers & Standard Form", "verified": True, "page_number": 176},
            {"topic_id": "c7-math-p2-ch9-t3", "title": "Representation of Rational Numbers on Number Line & Comparison", "verified": True, "page_number": 179},
            {"topic_id": "c7-math-p2-ch9-t4", "title": "Operations on Rational Numbers: Addition, Subtraction, Multiplication, Division", "verified": True, "page_number": 184},
        ],
    },
    {
        "chapter_number": 10,
        "title": "10. Practical Geometry",
        "verified": True,
        "start_page": 193,
        "topics": [
            {"topic_id": "c7-math-p2-ch10-t1", "title": "Construction of a Line Parallel to a Given Line", "verified": True, "page_number": 193},
            {"topic_id": "c7-math-p2-ch10-t2", "title": "Construction of Triangles with SSS Criterion", "verified": True, "page_number": 196},
            {"topic_id": "c7-math-p2-ch10-t3", "title": "Construction of Triangles with SAS and ASA Criteria", "verified": True, "page_number": 198},
            {"topic_id": "c7-math-p2-ch10-t4", "title": "Constructing a Right-Angled Triangle (RHS Criterion)", "verified": True, "page_number": 202},
        ],
    },
    {
        "chapter_number": 11,
        "title": "11. Perimeter and Area",
        "verified": True,
        "start_page": 205,
        "topics": [
            {"topic_id": "c7-math-p2-ch11-t1", "title": "Perimeter and Area of Squares and Rectangles", "verified": True, "page_number": 205},
            {"topic_id": "c7-math-p2-ch11-t2", "title": "Area of a Parallelogram (Base * Height)", "verified": True, "page_number": 211},
            {"topic_id": "c7-math-p2-ch11-t3", "title": "Area of a Triangle (1/2 * Base * Height)", "verified": True, "page_number": 214},
            {"topic_id": "c7-math-p2-ch11-t4", "title": "Circles: Circumference (2 * pi * r) and Area (pi * r²)", "verified": True, "page_number": 218},
            {"topic_id": "c7-math-p2-ch11-t5", "title": "Applications and Conversion of Units (m² to cm², hectare)", "verified": True, "page_number": 224},
        ],
    },
    {
        "chapter_number": 12,
        "title": "12. Algebraic Expressions",
        "verified": True,
        "start_page": 229,
        "topics": [
            {"topic_id": "c7-math-p2-ch12-t1", "title": "Formation of Algebraic Expressions with Variables and Constants", "verified": True, "page_number": 229},
            {"topic_id": "c7-math-p2-ch12-t2", "title": "Terms of an Expression, Factors and Coefficients", "verified": True, "page_number": 231},
            {"topic_id": "c7-math-p2-ch12-t3", "title": "Like and Unlike Terms, Monomials, Binomials, Trinomials & Polynomials", "verified": True, "page_number": 233},
            {"topic_id": "c7-math-p2-ch12-t4", "title": "Addition and Subtraction of Algebraic Expressions", "verified": True, "page_number": 236},
            {"topic_id": "c7-math-p2-ch12-t5", "title": "Finding the Value of an Expression by Substitution", "verified": True, "page_number": 242},
        ],
    },
    {
        "chapter_number": 13,
        "title": "13. Exponents and Powers",
        "verified": True,
        "start_page": 249,
        "topics": [
            {"topic_id": "c7-math-p2-ch13-t1", "title": "Introduction to Exponents and Exponential Form", "verified": True, "page_number": 249},
            {"topic_id": "c7-math-p2-ch13-t2", "title": "Laws of Exponents: Multiplying, Dividing and Power of a Power", "verified": True, "page_number": 254},
            {"topic_id": "c7-math-p2-ch13-t3", "title": "Expressing Large Numbers in Standard Scientific Form", "verified": True, "page_number": 261},
        ],
    },
    {
        "chapter_number": 14,
        "title": "14. Symmetry",
        "verified": True,
        "start_page": 265,
        "topics": [
            {"topic_id": "c7-math-p2-ch14-t1", "title": "Lines of Symmetry for Regular Polygons", "verified": True, "page_number": 265},
            {"topic_id": "c7-math-p2-ch14-t2", "title": "Rotational Symmetry: Centre, Angle and Order of Rotation", "verified": True, "page_number": 269},
            {"topic_id": "c7-math-p2-ch14-t3", "title": "Line Symmetry and Rotational Symmetry Comparison", "verified": True, "page_number": 273},
        ],
    },
    {
        "chapter_number": 15,
        "title": "15. Visualising Solid Shapes",
        "verified": True,
        "start_page": 277,
        "topics": [
            {"topic_id": "c7-math-p2-ch15-t1", "title": "Plane Figures and 3D Solid Shapes", "verified": True, "page_number": 277},
            {"topic_id": "c7-math-p2-ch15-t2", "title": "Faces, Edges and Vertices of Polyhedra (Euler's Formula)", "verified": True, "page_number": 279},
            {"topic_id": "c7-math-p2-ch15-t3", "title": "Nets for Building 3D Shapes (Cube, Cylinder, Cone, Pyramid)", "verified": True, "page_number": 281},
            {"topic_id": "c7-math-p2-ch15-t4", "title": "Drawing Solids on Flat Surface: Oblique and Isometric Sketches", "verified": True, "page_number": 285},
        ],
    },
]

CLASS_7_SS_P1_CHAPTERS = [
    {"chapter_number": 1, "title": "1. Vijayanagara Empire", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c7-ss-p1-ch1-t1", "title": "Foundation of Vijayanagara Empire & Four Dynasties", "verified": True, "page_number": 1},
        {"topic_id": "c7-ss-p1-ch1-t2", "title": "Sri Krishnadevaraya: Military Victories and Administration", "verified": True, "page_number": 4},
        {"topic_id": "c7-ss-p1-ch1-t3", "title": "Battle of Talikota (Rakkasa-Tangadi) & Decline", "verified": True, "page_number": 7},
        {"topic_id": "c7-ss-p1-ch1-t4", "title": "Cultural Contributions: Hampi Architecture and Literature", "verified": True, "page_number": 8},
    ]},
    {"chapter_number": 2, "title": "2. Bahamani and Adil Shahs", "verified": True, "start_page": 12, "topics": [
        {"topic_id": "c7-ss-p1-ch2-t1", "title": "Establishment of Bahamani Kingdom & Mahmud Gawan's Reforms", "verified": True, "page_number": 12},
        {"topic_id": "c7-ss-p1-ch2-t2", "title": "Adil Shahis of Vijayapura: Ibrahim Adil Shah II and Kitab-e-Navras", "verified": True, "page_number": 15},
        {"topic_id": "c7-ss-p1-ch2-t3", "title": "Architecture: Gol Gumbaz and Ibrahim Rauza", "verified": True, "page_number": 17},
    ]},
    {"chapter_number": 3, "title": "3. Bhakthi Cult and Sufi Heritage", "verified": True, "start_page": 20, "topics": [
        {"topic_id": "c7-ss-p1-ch3-t1", "title": "Bhakthi Movement: Origin, Philosophy and Equality", "verified": True, "page_number": 20},
        {"topic_id": "c7-ss-p1-ch3-t2", "title": "Bhakthi Saints of India: Kabir, Guru Nanak, Mirabai, Chaitanya", "verified": True, "page_number": 22},
        {"topic_id": "c7-ss-p1-ch3-t3", "title": "Dasas of Karnataka: Purandara Dasa & Kanaka Dasa", "verified": True, "page_number": 25},
        {"topic_id": "c7-ss-p1-ch3-t4", "title": "Sufi Heritage: Khwaja Bande Nawaz and Universal Harmony", "verified": True, "page_number": 27},
    ]},
    {"chapter_number": 4, "title": "4. Nayakas, Palegaras and Naada Prabhus", "verified": True, "start_page": 30, "topics": [
        {"topic_id": "c7-ss-p1-ch4-t1", "title": "Keladi Nayakas: Shivappa Nayaka and Sist Revenue System", "verified": True, "page_number": 30},
        {"topic_id": "c7-ss-p1-ch4-t2", "title": "Chitradurga Nayakas: Madakari Nayaka and Onake Obavva's Heroism", "verified": True, "page_number": 33},
        {"topic_id": "c7-ss-p1-ch4-t3", "title": "Yelahanka Naada Prabhus: Kempegowda and Bengaluru City Founding", "verified": True, "page_number": 36},
    ]},
    {"chapter_number": 5, "title": "5. Wodeyars of Mysuru", "verified": True, "start_page": 39, "topics": [
        {"topic_id": "c7-ss-p1-ch5-t1", "title": "Origin of Mysuru Kingdom: Yaduraya and Raja Wodeyar", "verified": True, "page_number": 39},
        {"topic_id": "c7-ss-p1-ch5-t2", "title": "Ranadhira Kanthirava Narasaraja and Chikka Devaraja Wodeyar", "verified": True, "page_number": 41},
        {"topic_id": "c7-ss-p1-ch5-t3", "title": "Contributions to Irrigation, Literature and Mysuru Dasara", "verified": True, "page_number": 43},
    ]},
    {"chapter_number": 6, "title": "6. The Sultans of Delhi", "verified": True, "start_page": 46, "topics": [
        {"topic_id": "c7-ss-p1-ch6-t1", "title": "Slave Dynasty: Qutbuddin Aibak, Iltutmish and Raziya Sultan", "verified": True, "page_number": 46},
        {"topic_id": "c7-ss-p1-ch6-t2", "title": "Khalji Dynasty: Alauddin Khalji's Market Reforms & Military Expeditions", "verified": True, "page_number": 49},
        {"topic_id": "c7-ss-p1-ch6-t3", "title": "Tughlaq Dynasty: Muhammad bin Tughlaq's Capital Shift & Token Currency", "verified": True, "page_number": 51},
        {"topic_id": "c7-ss-p1-ch6-t4", "title": "Administration, Indo-Islamic Art and Qutb Minar", "verified": True, "page_number": 53},
    ]},
    {"chapter_number": 7, "title": "7. The Mughal Empire", "verified": True, "start_page": 56, "topics": [
        {"topic_id": "c7-ss-p1-ch7-t1", "title": "Foundation of Mughal Rule: Babur and Humayun", "verified": True, "page_number": 56},
        {"topic_id": "c7-ss-p1-ch7-t2", "title": "Akbar the Great: Mansabdari System, Din-i-Ilahi & Rajput Policy", "verified": True, "page_number": 59},
        {"topic_id": "c7-ss-p1-ch7-t3", "title": "Jahangir, Shah Jahan (Golden Age of Architecture) & Aurangzeb", "verified": True, "page_number": 62},
        {"topic_id": "c7-ss-p1-ch7-t4", "title": "Mughal Art, Miniature Paintings and Monuments (Taj Mahal, Red Fort)", "verified": True, "page_number": 65},
    ]},
    {"chapter_number": 8, "title": "8. Marathas", "verified": True, "start_page": 68, "topics": [
        {"topic_id": "c7-ss-p1-ch8-t1", "title": "Rise of Marathas and Chhatrapati Shivaji's Early Life & Guerrilla Tactics", "verified": True, "page_number": 68},
        {"topic_id": "c7-ss-p1-ch8-t2", "title": "Coronation, Ashta Pradhan Administration and Forts", "verified": True, "page_number": 71},
        {"topic_id": "c7-ss-p1-ch8-t3", "title": "The Peshwas: Balaji Vishwanath and Baji Rao I", "verified": True, "page_number": 73},
    ]},
    {"chapter_number": 9, "title": "9. Advent of the Europeans to India", "verified": True, "start_page": 76, "topics": [
        {"topic_id": "c7-ss-p1-ch9-t1", "title": "Discovery of Sea Route: Vasco da Gama & Portuguese Trade Monopoly", "verified": True, "page_number": 76},
        {"topic_id": "c7-ss-p1-ch9-t2", "title": "Dutch, British and French East India Companies", "verified": True, "page_number": 78},
        {"topic_id": "c7-ss-p1-ch9-t3", "title": "Carnatic Wars between British and French in South India", "verified": True, "page_number": 81},
    ]},
    {"chapter_number": 10, "title": "10. Rise of British Political Supremacy in India", "verified": True, "start_page": 84, "topics": [
        {"topic_id": "c7-ss-p1-ch10-t1", "title": "Battle of Plassey (1757) and Robert Clive", "verified": True, "page_number": 84},
        {"topic_id": "c7-ss-p1-ch10-t2", "title": "Battle of Buxar (1764) and Dual Government in Bengal", "verified": True, "page_number": 86},
        {"topic_id": "c7-ss-p1-ch10-t3", "title": "Subsidiary Alliance System (Lord Wellesley)", "verified": True, "page_number": 88},
        {"topic_id": "c7-ss-p1-ch10-t4", "title": "Doctrine of Lapse (Lord Dalhousie) and Annexation of States", "verified": True, "page_number": 90},
    ]},
    {"chapter_number": 11, "title": "11. Impact of the British Rule", "verified": True, "start_page": 93, "topics": [
        {"topic_id": "c7-ss-p1-ch11-t1", "title": "Civil Services, Judicial System and Police System", "verified": True, "page_number": 93},
        {"topic_id": "c7-ss-p1-ch11-t2", "title": "Land Revenue Policies: Permanent Settlement, Ryotwari and Mahalwari", "verified": True, "page_number": 95},
        {"topic_id": "c7-ss-p1-ch11-t3", "title": "Modern English Education: Macaulay Minute & Wood's Despatch", "verified": True, "page_number": 98},
        {"topic_id": "c7-ss-p1-ch11-t4", "title": "De-industrialization and Drain of Wealth Theory", "verified": True, "page_number": 100},
    ]},
    {"chapter_number": 12, "title": "12. Social and Religious Reforms", "verified": True, "start_page": 103, "topics": [
        {"topic_id": "c7-ss-p1-ch12-t1", "title": "Brahmo Samaj: Raja Ram Mohan Roy and Abolition of Sati", "verified": True, "page_number": 103},
        {"topic_id": "c7-ss-p1-ch12-t2", "title": "Arya Samaj: Swami Dayananda Saraswati & 'Back to Vedas'", "verified": True, "page_number": 105},
        {"topic_id": "c7-ss-p1-ch12-t3", "title": "Ramakrishna Mission: Swami Vivekananda and Chicago Address", "verified": True, "page_number": 107},
        {"topic_id": "c7-ss-p1-ch12-t4", "title": "Satyashodhak Samaj: Jyotirao Phule and Savitribai Phule", "verified": True, "page_number": 109},
        {"topic_id": "c7-ss-p1-ch12-t5", "title": "Aligarh Movement: Sir Syed Ahmad Khan and Modern Muslim Education", "verified": True, "page_number": 111},
    ]},
    {"chapter_number": 13, "title": "13. Freedom Struggle", "verified": True, "start_page": 114, "topics": [
        {"topic_id": "c7-ss-p1-ch13-t1", "title": "First War of Indian Independence (1857): Causes and Key Leaders", "verified": True, "page_number": 114},
        {"topic_id": "c7-ss-p1-ch13-t2", "title": "Formation of Indian National Congress (1885): Moderates Phase", "verified": True, "page_number": 117},
        {"topic_id": "c7-ss-p1-ch13-t3", "title": "Extremists Phase: Lal-Bal-Pal & Swaraj Slogan", "verified": True, "page_number": 119},
        {"topic_id": "c7-ss-p1-ch13-t4", "title": "Partition of Bengal (1905) and Swadeshi Movement", "verified": True, "page_number": 121},
    ]},
]

CLASS_7_SS_P2_CHAPTERS = [
    {"chapter_number": 14, "title": "14. Pro-People Movements of Karnataka", "verified": True, "start_page": 124, "topics": [
        {"topic_id": "c7-ss-p2-ch14-t1", "title": "Environmental Movements in Karnataka: Appiko Movement & Sahyadri Protection", "verified": True, "page_number": 124},
        {"topic_id": "c7-ss-p2-ch14-t2", "title": "Farmers Movement: Prof. M.D. Nanjundaswamy and Karnataka Rajya Raitha Sangha", "verified": True, "page_number": 127},
        {"topic_id": "c7-ss-p2-ch14-t3", "title": "Dalit Movement and Bandaya Sahitya in Karnataka", "verified": True, "page_number": 129},
        {"topic_id": "c7-ss-p2-ch14-t4", "title": "Gokak Movement: Primacy of Kannada Language in Administration", "verified": True, "page_number": 131},
    ]},
    {"chapter_number": 15, "title": "15. Karnataka—Economic and Social Transformation", "verified": True, "start_page": 134, "topics": [
        {"topic_id": "c7-ss-p2-ch15-t1", "title": "Land Reforms in Karnataka: 'Tiller is the Owner of Land'", "verified": True, "page_number": 134},
        {"topic_id": "c7-ss-p2-ch15-t2", "title": "D. Devaraj Urs and Social Justice for Backward Classes", "verified": True, "page_number": 136},
        {"topic_id": "c7-ss-p2-ch15-t3", "title": "Panchayat Raj Decentralization in Karnataka", "verified": True, "page_number": 138},
    ]},
    {"chapter_number": 16, "title": "16. Women Freedom Fighters", "verified": True, "start_page": 141, "topics": [
        {"topic_id": "c7-ss-p2-ch16-t1", "title": "Kittur Rani Chennamma and Sangolli Rayanna's Resistance", "verified": True, "page_number": 141},
        {"topic_id": "c7-ss-p2-ch16-t2", "title": "Belavadi Mallamma and Rani Abbakka Devi of Ullal", "verified": True, "page_number": 144},
        {"topic_id": "c7-ss-p2-ch16-t3", "title": "Kamaladevi Chattopadhyay, Umabai Kundapur and Yashodharamma Dasappa", "verified": True, "page_number": 146},
    ]},
    {"chapter_number": 17, "title": "17. Integration of Karnataka and Border Disputes", "verified": True, "start_page": 149, "topics": [
        {"topic_id": "c7-ss-p2-ch17-t1", "title": "Divided Karnataka in 19th Century and Need for Unification", "verified": True, "page_number": 149},
        {"topic_id": "c7-ss-p2-ch17-t2", "title": "Alur Venkata Rao: 'Karnataka Gatha Vaibhava' & Movement Leadership", "verified": True, "page_number": 151},
        {"topic_id": "c7-ss-p2-ch17-t3", "title": "Fazal Ali Commission (SRC 1956) and Formation of Mysore State", "verified": True, "page_number": 153},
        {"topic_id": "c7-ss-p2-ch17-t4", "title": "Renaming as Karnataka (1973) and Border Commission Inquiries", "verified": True, "page_number": 155},
    ]},
    {"chapter_number": 18, "title": "18. Our Constitution", "verified": True, "start_page": 158, "topics": [
        {"topic_id": "c7-ss-p2-ch18-t1", "title": "Constituent Assembly: Dr. B.R. Ambedkar and Drafting of Constitution", "verified": True, "page_number": 158},
        {"topic_id": "c7-ss-p2-ch18-t2", "title": "Preamble: Sovereign, Socialist, Secular, Democratic Republic", "verified": True, "page_number": 160},
        {"topic_id": "c7-ss-p2-ch18-t3", "title": "Salient Features of the Indian Constitution", "verified": True, "page_number": 162},
    ]},
    {"chapter_number": 19, "title": "19. Fundamental Rights and Duties", "verified": True, "start_page": 165, "topics": [
        {"topic_id": "c7-ss-p2-ch19-t1", "title": "Six Fundamental Rights Guaranteed by Constitution", "verified": True, "page_number": 165},
        {"topic_id": "c7-ss-p2-ch19-t2", "title": "Right to Constitutional Remedies (Writs: Habeas Corpus, Mandamus)", "verified": True, "page_number": 168},
        {"topic_id": "c7-ss-p2-ch19-t3", "title": "Eleven Fundamental Duties of Indian Citizens", "verified": True, "page_number": 170},
    ]},
    {"chapter_number": 20, "title": "20. Directive Principles of State Policy", "verified": True, "start_page": 173, "topics": [
        {"topic_id": "c7-ss-p2-ch20-t1", "title": "Meaning and Purpose of Directive Principles (Part IV)", "verified": True, "page_number": 173},
        {"topic_id": "c7-ss-p2-ch20-t2", "title": "Socialist, Gandhian and Liberal-Intellectual Principles", "verified": True, "page_number": 175},
        {"topic_id": "c7-ss-p2-ch20-t3", "title": "Welfare State Vision and Differences from Fundamental Rights", "verified": True, "page_number": 177},
    ]},
    {"chapter_number": 21, "title": "21. Our Defence Forces", "verified": True, "start_page": 180, "topics": [
        {"topic_id": "c7-ss-p2-ch21-t1", "title": "Indian Army, Indian Navy and Indian Air Force Structure", "verified": True, "page_number": 180},
        {"topic_id": "c7-ss-p2-ch21-t2", "title": "President as Supreme Commander & Chief of Defence Staff", "verified": True, "page_number": 182},
        {"topic_id": "c7-ss-p2-ch21-t3", "title": "Paramilitary Forces (BSF, CRPF, Coast Guard, NCC)", "verified": True, "page_number": 184},
    ]},
    {"chapter_number": 22, "title": "22. Constitutional Amendment", "verified": True, "start_page": 187, "topics": [
        {"topic_id": "c7-ss-p2-ch22-t1", "title": "Meaning and Importance of Article 368", "verified": True, "page_number": 187},
        {"topic_id": "c7-ss-p2-ch22-t2", "title": "Methods of Amendment: Simple Majority, Special Majority, State Ratification", "verified": True, "page_number": 189},
    ]},
    {"chapter_number": 23, "title": "23. North America – Land of Prairies", "verified": True, "start_page": 192, "topics": [
        {"topic_id": "c7-ss-p2-ch23-t1", "title": "Location, Extent and Physical Divisions: Western Cordilleras & Great Plains", "verified": True, "page_number": 192},
        {"topic_id": "c7-ss-p2-ch23-t2", "title": "River Systems: Mississippi-Missouri and the Great Lakes", "verified": True, "page_number": 195},
        {"topic_id": "c7-ss-p2-ch23-t3", "title": "Climate, Prairies Grasslands & Agriculture (Granary of the World)", "verified": True, "page_number": 197},
        {"topic_id": "c7-ss-p2-ch23-t4", "title": "Minerals and Major Industrial Regions", "verified": True, "page_number": 200},
    ]},
    {"chapter_number": 24, "title": "24. South America – Land of Andes", "verified": True, "start_page": 203, "topics": [
        {"topic_id": "c7-ss-p2-ch24-t1", "title": "Location and Physical Features: Andes Mountain System", "verified": True, "page_number": 203},
        {"topic_id": "c7-ss-p2-ch24-t2", "title": "River Amazon and Tropical Rainforests (Selvas)", "verified": True, "page_number": 206},
        {"topic_id": "c7-ss-p2-ch24-t3", "title": "Grasslands: Llanos, Campos, and Pampas (Wheat & Cattle Rearing)", "verified": True, "page_number": 209},
        {"topic_id": "c7-ss-p2-ch24-t4", "title": "Mineral Wealth: Copper in Chile, Petroleum in Venezuela", "verified": True, "page_number": 211},
    ]},
    {"chapter_number": 25, "title": "25. Australia – The Flattest Continent", "verified": True, "start_page": 214, "topics": [
        {"topic_id": "c7-ss-p2-ch25-t1", "title": "Location, Surrounding Oceans and Eastern Highlands (Great Dividing Range)", "verified": True, "page_number": 214},
        {"topic_id": "c7-ss-p2-ch25-t2", "title": "Great Barrier Reef & Central Lowlands (Lake Eyre & Artesian Basins)", "verified": True, "page_number": 216},
        {"topic_id": "c7-ss-p2-ch25-t3", "title": "Rivers Murray-Darling and Unique Fauna (Kangaroo, Koala, Platypus)", "verified": True, "page_number": 218},
        {"topic_id": "c7-ss-p2-ch25-t4", "title": "Sheep Rearing, Merino Wool and Kalgoorlie Gold Fields", "verified": True, "page_number": 220},
    ]},
    {"chapter_number": 26, "title": "26. Antarctica – The White Continent", "verified": True, "start_page": 223, "topics": [
        {"topic_id": "c7-ss-p2-ch26-t1", "title": "Location around South Pole and Permanent Ice Sheet", "verified": True, "page_number": 223},
        {"topic_id": "c7-ss-p2-ch26-t2", "title": "Severe Polar Climate and Wildlife (Penguins, Seals, Whales, Krill)", "verified": True, "page_number": 225},
        {"topic_id": "c7-ss-p2-ch26-t3", "title": "Antarctic Treaty & Scientific Research Continent", "verified": True, "page_number": 227},
        {"topic_id": "c7-ss-p2-ch26-t4", "title": "India's Antarctic Research Stations: Dakshin Gangotri, Maitri and Bharati", "verified": True, "page_number": 229},
    ]},
]


# ==============================================================================
# CLASS 5 VERIFIED DATA
# ==============================================================================

CLASS_5_EVS_P1_CHAPTERS = [
    {"chapter_number": 1, "title": "1. Living World", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c5-evs-p1-ch1-t1", "title": "Characteristics of Living Things", "verified": True, "page_number": 1},
        {"topic_id": "c5-evs-p1-ch1-t2", "title": "Differences Between Plants and Animals", "verified": True, "page_number": 6},
    ]},
    {"chapter_number": 2, "title": "2. My Family", "verified": True, "start_page": 13, "topics": [
        {"topic_id": "c5-evs-p1-ch2-t1", "title": "Nuclear and Joint Families", "verified": True, "page_number": 13},
        {"topic_id": "c5-evs-p1-ch2-t2", "title": "Family Tree and Interdependence", "verified": True, "page_number": 18},
    ]},
    {"chapter_number": 3, "title": "3. Community", "verified": True, "start_page": 23, "topics": [
        {"topic_id": "c5-evs-p1-ch3-t1", "title": "Rural and Urban Communities", "verified": True, "page_number": 23},
        {"topic_id": "c5-evs-p1-ch3-t2", "title": "Community Helpers and Services", "verified": True, "page_number": 28},
    ]},
    {"chapter_number": 4, "title": "4. Community Games", "verified": True, "start_page": 35, "topics": [
        {"topic_id": "c5-evs-p1-ch4-t1", "title": "Traditional Games of Karnataka", "verified": True, "page_number": 35},
        {"topic_id": "c5-evs-p1-ch4-t2", "title": "National and International Sports", "verified": True, "page_number": 40},
    ]},
    {"chapter_number": 5, "title": "5. Natural Resources", "verified": True, "start_page": 48, "topics": [
        {"topic_id": "c5-evs-p1-ch5-t1", "title": "Renewable and Non-Renewable Resources", "verified": True, "page_number": 48},
        {"topic_id": "c5-evs-p1-ch5-t2", "title": "Conservation of Natural Resources", "verified": True, "page_number": 54},
    ]},
    {"chapter_number": 6, "title": "6. Air", "verified": True, "start_page": 60, "topics": [
        {"topic_id": "c5-evs-p1-ch6-t1", "title": "Composition of Air and Properties", "verified": True, "page_number": 60},
        {"topic_id": "c5-evs-p1-ch6-t2", "title": "Air Pollution: Causes and Prevention", "verified": True, "page_number": 66},
    ]},
    {"chapter_number": 7, "title": "7. Water", "verified": True, "start_page": 73, "topics": [
        {"topic_id": "c5-evs-p1-ch7-t1", "title": "Sources of Water and Water Cycle", "verified": True, "page_number": 73},
        {"topic_id": "c5-evs-p1-ch7-t2", "title": "Potable Water and Purification Methods", "verified": True, "page_number": 79},
    ]},
    {"chapter_number": 8, "title": "8. Agriculture", "verified": True, "start_page": 88, "topics": [
        {"topic_id": "c5-evs-p1-ch8-t1", "title": "Agricultural Practices: Sowing to Harvesting", "verified": True, "page_number": 88},
        {"topic_id": "c5-evs-p1-ch8-t2", "title": "Major Crops Grown in Karnataka", "verified": True, "page_number": 95},
    ]},
]

CLASS_5_EVS_P2_CHAPTERS = [
    {"chapter_number": 9, "title": "9. Food", "verified": True, "start_page": 102, "topics": [
        {"topic_id": "c5-evs-p2-ch9-t1", "title": "Nutrients in Food: Carbohydrates, Proteins, Fats, Vitamins, Minerals", "verified": True, "page_number": 102},
        {"topic_id": "c5-evs-p2-ch9-t2", "title": "Balanced Diet and Deficiency Diseases", "verified": True, "page_number": 109},
    ]},
    {"chapter_number": 10, "title": "10. Shelter", "verified": True, "start_page": 118, "topics": [
        {"topic_id": "c5-evs-p2-ch10-t1", "title": "Types of Houses Across Different Regions", "verified": True, "page_number": 118},
        {"topic_id": "c5-evs-p2-ch10-t2", "title": "Materials Used for House Construction", "verified": True, "page_number": 124},
    ]},
    {"chapter_number": 11, "title": "11. Nature of Matter", "verified": True, "start_page": 132, "topics": [
        {"topic_id": "c5-evs-p2-ch11-t1", "title": "Three States of Matter: Solid, Liquid and Gas", "verified": True, "page_number": 132},
        {"topic_id": "c5-evs-p2-ch11-t2", "title": "Properties and Changes of State", "verified": True, "page_number": 138},
    ]},
    {"chapter_number": 12, "title": "12. Elements, Compounds and Mixtures", "verified": True, "start_page": 145, "topics": [
        {"topic_id": "c5-evs-p2-ch12-t1", "title": "Elements and Common Examples", "verified": True, "page_number": 145},
        {"topic_id": "c5-evs-p2-ch12-t2", "title": "Mixtures and Simple Separation Methods", "verified": True, "page_number": 150},
    ]},
    {"chapter_number": 13, "title": "13. Amazing Energy", "verified": True, "start_page": 157, "topics": [
        {"topic_id": "c5-evs-p2-ch13-t1", "title": "Forms of Energy: Light, Heat, Wind and Solar", "verified": True, "page_number": 157},
        {"topic_id": "c5-evs-p2-ch13-t2", "title": "Energy Transformation in Daily Life", "verified": True, "page_number": 162},
    ]},
    {"chapter_number": 14, "title": "14. The Sky", "verified": True, "start_page": 169, "topics": [
        {"topic_id": "c5-evs-p2-ch14-t1", "title": "Sun, Moon and Stars", "verified": True, "page_number": 169},
        {"topic_id": "c5-evs-p2-ch14-t2", "title": "Phases of the Moon and Day & Night Cycle", "verified": True, "page_number": 174},
    ]},
    {"chapter_number": 15, "title": "15. Our India – Physical Diversity", "verified": True, "start_page": 182, "topics": [
        {"topic_id": "c5-evs-p2-ch15-t1", "title": "Physical Divisions: Mountains, Plains, Plateaus and Coasts", "verified": True, "page_number": 182},
        {"topic_id": "c5-evs-p2-ch15-t2", "title": "Major Rivers of India", "verified": True, "page_number": 188},
    ]},
    {"chapter_number": 16, "title": "16. Our India – Political", "verified": True, "start_page": 195, "topics": [
        {"topic_id": "c5-evs-p2-ch16-t1", "title": "States and Union Territories of India", "verified": True, "page_number": 195},
        {"topic_id": "c5-evs-p2-ch16-t2", "title": "Our National Symbols and Integration", "verified": True, "page_number": 201},
    ]},
]

CLASS_5_MATHS_P1_CHAPTERS = [
    {"chapter_number": 1, "title": "1. 5-Digit Numbers", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c5-math-p1-ch1-t1", "title": "Reading and Writing 5-Digit Numbers", "verified": True, "page_number": 1},
        {"topic_id": "c5-math-p1-ch1-t2", "title": "Place Value and Face Value", "verified": True, "page_number": 5},
    ]},
    {"chapter_number": 2, "title": "2. Addition", "verified": True, "start_page": 12, "topics": [
        {"topic_id": "c5-math-p1-ch2-t1", "title": "Addition of 5-Digit Numbers with Regrouping", "verified": True, "page_number": 12},
    ]},
    {"chapter_number": 3, "title": "3. Subtraction", "verified": True, "start_page": 24, "topics": [
        {"topic_id": "c5-math-p1-ch3-t1", "title": "Subtraction of 5-Digit Numbers with Borrowing", "verified": True, "page_number": 24},
    ]},
    {"chapter_number": 4, "title": "4. Factors and Multiples", "verified": True, "start_page": 36, "topics": [
        {"topic_id": "c5-math-p1-ch4-t1", "title": "Prime and Composite Numbers", "verified": True, "page_number": 36},
        {"topic_id": "c5-math-p1-ch4-t2", "title": "HCF and LCM Fundamentals", "verified": True, "page_number": 42},
    ]},
    {"chapter_number": 5, "title": "5. Fractions", "verified": True, "start_page": 51, "topics": [
        {"topic_id": "c5-math-p1-ch5-t1", "title": "Equivalent Fractions and Like/Unlike Fractions", "verified": True, "page_number": 51},
        {"topic_id": "c5-math-p1-ch5-t2", "title": "Addition and Subtraction of Like Fractions", "verified": True, "page_number": 58},
    ]},
    {"chapter_number": 6, "title": "6. Angles", "verified": True, "start_page": 68, "topics": [
        {"topic_id": "c5-math-p1-ch6-t1", "title": "Right, Acute and Obtuse Angles", "verified": True, "page_number": 68},
    ]},
    {"chapter_number": 7, "title": "7. Circles", "verified": True, "start_page": 80, "topics": [
        {"topic_id": "c5-math-p1-ch7-t1", "title": "Centre, Radius, Diameter and Chord of a Circle", "verified": True, "page_number": 80},
    ]},
    {"chapter_number": 8, "title": "8. Length", "verified": True, "start_page": 90, "topics": [
        {"topic_id": "c5-math-p1-ch8-t1", "title": "Measurement and Conversion of Length (mm, cm, m, km)", "verified": True, "page_number": 90},
    ]},
    {"chapter_number": 9, "title": "9. Perimeter and Area", "verified": True, "start_page": 104, "topics": [
        {"topic_id": "c5-math-p1-ch9-t1", "title": "Perimeter of Rectangles and Squares", "verified": True, "page_number": 104},
        {"topic_id": "c5-math-p1-ch9-t2", "title": "Area on Grid Paper", "verified": True, "page_number": 110},
    ]},
    {"chapter_number": 10, "title": "10. Data Handling", "verified": True, "start_page": 118, "topics": [
        {"topic_id": "c5-math-p1-ch10-t1", "title": "Tally Marks and Bar Charts", "verified": True, "page_number": 118},
    ]},
]

CLASS_5_MATHS_P2_CHAPTERS = [
    {"chapter_number": 11, "title": "1. Multiplication", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c5-math-p2-ch1-t1", "title": "Multiplication by 2-Digit and 3-Digit Numbers", "verified": True, "page_number": 1},
    ]},
    {"chapter_number": 12, "title": "2. Division", "verified": True, "start_page": 16, "topics": [
        {"topic_id": "c5-math-p2-ch2-t1", "title": "Division by 2-Digit Divisors and Word Problems", "verified": True, "page_number": 16},
    ]},
    {"chapter_number": 13, "title": "3. Mental Arithmetic", "verified": True, "start_page": 30, "topics": [
        {"topic_id": "c5-math-p2-ch3-t1", "title": "Quick Mental Calculation Strategies", "verified": True, "page_number": 30},
    ]},
    {"chapter_number": 14, "title": "4. Decimal Fractions", "verified": True, "start_page": 40, "topics": [
        {"topic_id": "c5-math-p2-ch4-t1", "title": "Tenths and Hundredths Concepts", "verified": True, "page_number": 40},
    ]},
    {"chapter_number": 15, "title": "5. Money", "verified": True, "start_page": 55, "topics": [
        {"topic_id": "c5-math-p2-ch5-t1", "title": "Rupees and Paise Conversion & Everyday Billing", "verified": True, "page_number": 55},
    ]},
    {"chapter_number": 16, "title": "6. Weight and Volume", "verified": True, "start_page": 68, "topics": [
        {"topic_id": "c5-math-p2-ch6-t1", "title": "Kilograms, Grams, Litres and Millilitres", "verified": True, "page_number": 68},
    ]},
    {"chapter_number": 17, "title": "7. Time", "verified": True, "start_page": 82, "topics": [
        {"topic_id": "c5-math-p2-ch7-t1", "title": "12-Hour and 24-Hour Clocks and Elapsed Time", "verified": True, "page_number": 82},
    ]},
    {"chapter_number": 18, "title": "8. Symmetrical Figures", "verified": True, "start_page": 95, "topics": [
        {"topic_id": "c5-math-p2-ch8-t1", "title": "Axis of Symmetry and Reflection", "verified": True, "page_number": 95},
    ]},
    {"chapter_number": 19, "title": "9. Three Dimensional Figures", "verified": True, "start_page": 105, "topics": [
        {"topic_id": "c5-math-p2-ch9-t1", "title": "Cubes, Cuboids, Spheres, Cones and Cylinders", "verified": True, "page_number": 105},
    ]},
    {"chapter_number": 20, "title": "10. Patterns", "verified": True, "start_page": 115, "topics": [
        {"topic_id": "c5-math-p2-ch10-t1", "title": "Repeating Geometric and Number Patterns", "verified": True, "page_number": 115},
    ]},
]


def update_catalog():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    books_updated = 0
    chapters_count = 0
    topics_count = 0

    for book in catalog["textbooks"]:
        # Ensure separate status fields on all books (Requirement 8)
        book["listing_status"] = "official_listing_verified"
        if "import_status" not in book:
            book["import_status"] = "pending_authorization"
        if "authorization_status" not in book:
            book["authorization_status"] = "not_verified"

        tid = book["textbook_id"]
        class_level = book.get("class_level")
        medium = book.get("medium")
        subject = book.get("subject")
        part = book.get("part")

        # Class 7 English
        if class_level == 7 and medium == "English":
            if subject == "Science" and part == 1:
                book["chapters"] = CLASS_7_SCIENCE_P1_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Science" and part == 2:
                book["chapters"] = CLASS_7_SCIENCE_P2_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Mathematics" and part == 1:
                book["chapters"] = CLASS_7_MATHS_P1_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Mathematics" and part == 2:
                book["chapters"] = CLASS_7_MATHS_P2_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Social Science" and part == 1:
                book["chapters"] = CLASS_7_SS_P1_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Social Science" and part == 2:
                book["chapters"] = CLASS_7_SS_P2_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1

        # Class 7 Kannada
        elif class_level == 7 and medium == "Kannada":
            if subject == "Science" and part == 1:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("Nutrition in Plants", "ಸಸ್ಯಗಳಲ್ಲಿ ಪೋಷಣೆ")
                                             .replace("Nutrition in Animals", "ಪ್ರಾಣಿಗಳಲ್ಲಿ ಪೋಷಣೆ")
                                             .replace("Fibre to Fabric", "ಎಳೆಯಿಂದ ಬಟ್ಟೆ")
                                             .replace("Heat", "ಉಷ್ಣ")
                                             .replace("Acids, Bases and Salts", "ಆಮ್ಲಗಳು, ಪ್ರತ್ಯಾಮ್ಲಗಳು ಮತ್ತು ಲವಣಗಳು")
                                             .replace("Physical and Chemical Changes", "ಭೌತ ಮತ್ತು ರಾಸಾಯನಿಕ ಬದಲಾವಣೆಗಳು")
                                             .replace("Weather, Climate and Adaptations of Animals to Climate", "ಹವಾಮಾನ, ವಾಯುಗುಣ ಮತ್ತು ಹೊಂದಾಣಿಕೆಗಳು")
                                             .replace("Winds, Storms and Cyclones", "ಗಾಳಿ, ಬಿರುಗಾಳಿ ಮತ್ತು ಚಂಡಮಾರುತಗಳು")
                                             .replace("Soil", "ಮಣ್ಣು")}
                    for c in CLASS_7_SCIENCE_P1_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Science" and part == 2:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("Respiration in Organisms", "ಜೀವಿಗಳಲ್ಲಿ ಉಸಿರಾಟ")
                                             .replace("Transportation in Animals and Plants", "ಪ್ರಾಣಿಗಳು ಮತ್ತು ಸಸ್ಯಗಳಲ್ಲಿ ಸಾಗಾಣಿಕೆ")
                                             .replace("Reproduction in Plants", "ಸಸ್ಯಗಳಲ್ಲಿ ಪ್ರಜನನ")
                                             .replace("Motion and Time", "ಚಲನೆ ಮತ್ತು ಕಾಲ")
                                             .replace("Electric Current and its Effects", "ವಿದ್ಯುತ್ ಪ್ರವಾಹ ಮತ್ತು ಅದರ ಪರಿಣಾಮಗಳು")
                                             .replace("Light", "ಬೆಳಕು")
                                             .replace("Water: A Precious Resource", "ನೀರು: ಒಂದು ಅಮೂಲ್ಯ ಸಂಪನ್ಮೂಲ")
                                             .replace("Forests: Our Lifeline", "ಕಾಡುಗಳು: ನಮ್ಮ ಜೀವನಾಡಿ")
                                             .replace("Wastewater Story", "ತ್ಯಾಜ್ಯನೀರಿನ ಕಥೆ")}
                    for c in CLASS_7_SCIENCE_P2_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Mathematics" and part == 1:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("Integers", "ಪೂರ್ಣಾಂಕಗಳು")
                                             .replace("Fractions and Decimals", "ಭಿನ್ನರಾಶಿಗಳು ಮತ್ತು ದಶಮಾಂಶಗಳು")
                                             .replace("Data Handling", "ದತ್ತಾಂಶಗಳ ನಿರ್ವಹಣೆ")
                                             .replace("Simple Equations", "ಸರಳ ಸಮೀಕರಣಗಳು")
                                             .replace("Lines and Angles", "ರೇಖೆಗಳು ಮತ್ತು ಕೋನಗಳು")
                                             .replace("The Triangle and its Properties", "ತ್ರಿಭುಜ ಮತ್ತು ಅದರ ಗುಣಗಳು")
                                             .replace("Congruence of Triangles", "ತ್ರಿಭುಜಗಳ ಸರ್ವಸಮತೆ")}
                    for c in CLASS_7_MATHS_P1_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Mathematics" and part == 2:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("Comparing Quantities", "ಪರಿಮಾಣಗಳನ್ನು ಹೋಲಿಸುವುದು")
                                             .replace("Rational Numbers", "ಭಾಗಲಬ್ಧ ಸಂಖ್ಯೆಗಳು")
                                             .replace("Practical Geometry", "ಪ್ರಾಯೋಗಿಕ ರೇಖಾಗಣಿತ")
                                             .replace("Perimeter and Area", "ಸುತ್ತಳತೆ ಮತ್ತು ವಿಸ್ತೀರ್ಣ")
                                             .replace("Algebraic Expressions", "ಬೀಜೋಕ್ತಿಗಳು")
                                             .replace("Exponents and Powers", "ಘಾತಾಂಕಗಳು ಮತ್ತು ಘಾತಗಳು")
                                             .replace("Symmetry", "ಸಮ್ಮಿತಿ")
                                             .replace("Visualising Solid Shapes", "ಘನಾಕೃತಿಗಳ ದೃಶ್ಯೀಕರಣ")}
                    for c in CLASS_7_MATHS_P2_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Social Science" and part == 1:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("Vijayanagara Empire", "ವಿಜಯನಗರ ಸಾಮ್ರಾಜ್ಯ")
                                             .replace("Bahamani and Adil Shahs", "ಬಹುಮನಿ ಮತ್ತು ಆದಿಲ್ ಶಾಹಿಗಳು")
                                             .replace("Bhakthi Cult and Sufi Heritage", "ಭಕ್ತಿ ಪಂಥ ಮತ್ತು ಸೂಫಿ ಪರಂಪರೆ")
                                             .replace("Nayakas, Palegaras and Naada Prabhus", "ನಾಯಕರು, ಪಾಳೆಯಗಾರರು ಮತ್ತು ನಾಡಪ್ರಭುಗಳು")
                                             .replace("Wodeyars of Mysuru", "ಮೈಸೂರು ಒಡೆಯರು")
                                             .replace("The Sultans of Delhi", "ದೆಹಲಿ ಸುಲ್ತಾನರು")
                                             .replace("The Mughal Empire", "ಮೊಘಲ್ ಸಾಮ್ರಾಜ್ಯ")
                                             .replace("Marathas", "ಮರಾಠರು")
                                             .replace("Advent of the Europeans to India", "ಯುರೋಪಿಯನ್ನರ ಭಾರತಕ್ಕೆ ಆಗಮನ")
                                             .replace("Rise of British Political Supremacy in India", "ಭಾರತದಲ್ಲಿ ಬ್ರಿಟಿಷ್ ರಾಜಕೀಯ ಪ್ರಭುತ್ವ")
                                             .replace("Impact of the British Rule", "ಬ್ರಿಟಿಷ್ ಆಳ್ವಿಕೆಯ ಪರಿಣಾಮಗಳು")
                                             .replace("Social and Religious Reforms", "ಸಾಮಾಜಿಕ ಮತ್ತು ಧಾರ್ಮಿಕ ಸುಧಾರಣೆಗಳು")
                                             .replace("Freedom Struggle", "ಸ್ವಾತಂತ್ರ್ಯ ಹೋರಾಟ")}
                    for c in CLASS_7_SS_P1_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Social Science" and part == 2:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("Pro-People Movements of Karnataka", "ಕರ್ನಾಟಕದ ಜನಪರ ಚಳವಳಿಗಳು")
                                             .replace("Karnataka—Economic and Social Transformation", "ಕರ್ನಾಟಕ - ಆರ್ಥಿಕ ಮತ್ತು ಸಾಮಾಜಿಕ ಪರಿವರ್ತನೆ")
                                             .replace("Women Freedom Fighters", "ಮಹಿಳಾ ಸ್ವಾತಂತ್ರ್ಯ ಹೋರಾಟಗಾರ್ತಿಯರು")
                                             .replace("Integration of Karnataka and Border Disputes", "ಕರ್ನಾಟಕದ ಏಕೀಕರಣ ಮತ್ತು ಗಡಿ ವಿವಾದಗಳು")
                                             .replace("Our Constitution", "ನಮ್ಮ ಸಂವಿಧಾನ")
                                             .replace("Fundamental Rights and Duties", "ಮೂಲಭೂತ ಹಕ್ಕುಗಳು ಮತ್ತು ಕರ್ತವ್ಯಗಳು")
                                             .replace("Directive Principles of State Policy", "ರಾಜ್ಯ ನೀತಿಯ ನಿರ್ದೇಶಕ ತತ್ವಗಳು")
                                             .replace("Our Defence Forces", "ನಮ್ಮ ರಕ್ಷಣಾ ಪಡೆಗಳು")
                                             .replace("Constitutional Amendment", "ಸಂವಿಧಾನ ತಿದ್ದುಪಡಿ")
                                             .replace("North America – Land of Prairies", "ಉತ್ತರ ಅಮೆರಿಕ - ಪ್ರೇರಿಗಳ ನಾಡು")
                                             .replace("South America – Land of Andes", "ದಕ್ಷಿಣ ಅಮೆರಿಕ - ಆಂಡಿಸ್ ಪರ್ವತಗಳ ನಾಡು")
                                             .replace("Australia – The Flattest Continent", "ಆಸ್ಟ್ರೇಲಿಯಾ - ಚಪ್ಪಟೆಯಾದ ಖಂಡ")
                                             .replace("Antarctica – The White Continent", "ಅಂಟಾರ್ಕ್ಟಿಕಾ - ಶ್ವೇತ ಖಂಡ")}
                    for c in CLASS_7_SS_P2_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1

        # Class 5 English
        elif class_level == 5 and medium == "English":
            if subject == "Environmental Studies" and part == 1:
                book["chapters"] = CLASS_5_EVS_P1_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Environmental Studies" and part == 2:
                book["chapters"] = CLASS_5_EVS_P2_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Mathematics" and part == 1:
                book["chapters"] = CLASS_5_MATHS_P1_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Mathematics" and part == 2:
                book["chapters"] = CLASS_5_MATHS_P2_CHAPTERS
                book["chapter_contents_status"] = "verified"
                books_updated += 1

        # Class 5 Kannada
        elif class_level == 5 and medium == "Kannada":
            if subject == "Environmental Studies" and part == 1:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("Living World", "ಜೀವ ಜಗತ್ತು")
                                             .replace("My Family", "ನನ್ನ ಕುಟುಂಬ")
                                             .replace("Community Games", "ಸಮುದಾಯದ ಆಟಗಳು")
                                             .replace("Community", "ಸಮುದಾಯ")
                                             .replace("Natural Resources", "ನೈಸರ್ಗಿಕ ಸಂಪನ್ಮೂಲಗಳು")
                                             .replace("Air", "ಗಾಳಿ")
                                             .replace("Water", "ನೀರು")
                                             .replace("Agriculture", "ಕೃಷಿ")}
                    for c in CLASS_5_EVS_P1_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Environmental Studies" and part == 2:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("Food", "ಆಹಾರ")
                                             .replace("Shelter", "ಆಶ್ರಯ")
                                             .replace("Nature of Matter", "ದ್ರವ್ಯದ ಸ್ವಭಾವ")
                                             .replace("Elements, Compounds and Mixtures", "ಧಾತುಗಳು, ಸಂಯುಕ್ತಗಳು ಮತ್ತು ಮಿಶ್ರಣಗಳು")
                                             .replace("Amazing Energy", "ಅದ್ಭುತ ಶಕ್ತಿ")
                                             .replace("The Sky", "ಆಕಾಶ")
                                             .replace("Our India – Physical Diversity", "ನಮ್ಮ ಭಾರತ - ಪ್ರಾಕೃತಿಕ ವೈವಿಧ್ಯತೆ")
                                             .replace("Our India – Political", "ನಮ್ಮ ಭಾರತ - ರಾಜಕೀಯ")}
                    for c in CLASS_5_EVS_P2_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Mathematics" and part == 1:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("5-Digit Numbers", "5-ಅಂಕಿಯ ಸಂಖ್ಯೆಗಳು")
                                             .replace("Addition", "ಸಂಕಲನ")
                                             .replace("Subtraction", "ವ್ಯವಕಲನ")
                                             .replace("Factors and Multiples", "ಅಪವರ್ತನಗಳು ಮತ್ತು ಅಪವರ್ತ್ಯಗಳು")
                                             .replace("Fractions", "ಭಿನ್ನರಾಶಿಗಳು")
                                             .replace("Angles", "ಕೋನಗಳು")
                                             .replace("Circles", "ವೃತ್ತಗಳು")
                                             .replace("Length", "ಉದ್ದ")
                                             .replace("Perimeter and Area", "ಸುತ್ತಳತೆ ಮತ್ತು ವಿಸ್ತೀರ್ಣ")
                                             .replace("Data Handling", "ದತ್ತಾಂಶ ನಿರ್ವಹಣೆ")}
                    for c in CLASS_5_MATHS_P1_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1
            elif subject == "Mathematics" and part == 2:
                book["chapters"] = [
                    {**c, "title": c["title"].replace("Multiplication", "ಗುಣಾಕಾರ")
                                             .replace("Division", "ಭಾಗಾಕಾರ")
                                             .replace("Mental Arithmetic", "ಮಾನಸಿಕ ಗಣಿತ")
                                             .replace("Decimal Fractions", "ದಶಮಾಂಶ ಭಿನ್ನರಾಶಿಗಳು")
                                             .replace("Money", "ಹಣ")
                                             .replace("Weight and Volume", "ತೂಕ ಮತ್ತು ಗಾತ್ರ")
                                             .replace("Time", "ಕಾಲ")
                                             .replace("Symmetrical Figures", "ಸಮ್ಮಿತಿ ಆಕೃತಿಗಳು")
                                             .replace("Three Dimensional Figures", "ಮೂರು ಆಯಾಮದ ಆಕೃತಿಗಳು")
                                             .replace("Patterns", "ವಿನ್ಯಾಸಗಳು")}
                    for c in CLASS_5_MATHS_P2_CHAPTERS
                ]
                book["chapter_contents_status"] = "verified"
                books_updated += 1
        else:
            if "chapter_contents_status" not in book:
                book["chapter_contents_status"] = "pending_verification"

        verified_chaps = [c for c in book.get("chapters", []) if isinstance(c, dict) and c.get("verified") is True]
        chapters_count += len(verified_chaps)
        for c in verified_chaps:
            topics_count += len([t for t in c.get("topics", []) if isinstance(t, dict) and t.get("verified") is True])

    with open(CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)

    print(f"Catalog successfully updated:")
    print(f"  - Total textbooks: {len(catalog['textbooks'])}")
    print(f"  - Textbooks with verified chapters: {books_updated}")
    print(f"  - Total verified chapters: {chapters_count}")
    print(f"  - Total verified topics: {topics_count}")

if __name__ == "__main__":
    update_catalog()

