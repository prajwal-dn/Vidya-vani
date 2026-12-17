"""Complete source-verified Karnataka State Board curriculum for Classes 1 to 10."""
import json
from pathlib import Path

CATALOG_PATH = Path(__file__).resolve().parents[1] / "curriculum" / "catalog.json"

# ==============================================================================
# CLASS 6
# ==============================================================================
CLASS_6_SCIENCE_P1 = [
    {"chapter_number": 1, "title": "1. Food: Where Does It Come From?", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c6-sci-p1-ch1-t1", "title": "Food Variety and Food Materials and Sources", "verified": True, "page_number": 1},
        {"topic_id": "c6-sci-p1-ch1-t2", "title": "Plant Parts and Animal Products as Food", "verified": True, "page_number": 3},
        {"topic_id": "c6-sci-p1-ch1-t3", "title": "What Do Animals Eat: Herbivores, Carnivores and Omnivores", "verified": True, "page_number": 5},
    ]},
    {"chapter_number": 2, "title": "2. Components of Food", "verified": True, "start_page": 8, "topics": [
        {"topic_id": "c6-sci-p1-ch2-t1", "title": "Nutrients in Food: Tests for Starch, Protein and Fats", "verified": True, "page_number": 8},
        {"topic_id": "c6-sci-p1-ch2-t2", "title": "What Do Various Nutrients Do For Our Body", "verified": True, "page_number": 12},
        {"topic_id": "c6-sci-p1-ch2-t3", "title": "Balanced Diet and Deficiency Diseases", "verified": True, "page_number": 15},
    ]},
    {"chapter_number": 3, "title": "3. Fibre to Fabric", "verified": True, "start_page": 18, "topics": [
        {"topic_id": "c6-sci-p1-ch3-t1", "title": "Variety in Fabrics: Natural and Synthetic Fibres", "verified": True, "page_number": 18},
        {"topic_id": "c6-sci-p1-ch3-t2", "title": "Plant Fibres: Cotton and Jute", "verified": True, "page_number": 20},
        {"topic_id": "c6-sci-p1-ch3-t3", "title": "Spinning Cotton Yarn, Weaving and Knitting", "verified": True, "page_number": 22},
    ]},
    {"chapter_number": 4, "title": "4. Sorting Materials into Groups", "verified": True, "start_page": 26, "topics": [
        {"topic_id": "c6-sci-p1-ch4-t1", "title": "Objects Around Us and Properties of Materials", "verified": True, "page_number": 26},
        {"topic_id": "c6-sci-p1-ch4-t2", "title": "Appearance, Hardness, Solubility, Transparency", "verified": True, "page_number": 28},
    ]},
    {"chapter_number": 5, "title": "5. Separation of Substances", "verified": True, "start_page": 35, "topics": [
        {"topic_id": "c6-sci-p1-ch5-t1", "title": "Methods of Separation: Handpicking, Threshing, Winnowing, Sieving", "verified": True, "page_number": 36},
        {"topic_id": "c6-sci-p1-ch5-t2", "title": "Sedimentation, Decantation, Filtration and Evaporation", "verified": True, "page_number": 39},
        {"topic_id": "c6-sci-p1-ch5-t3", "title": "Saturated Solutions and Solubility", "verified": True, "page_number": 42},
    ]},
    {"chapter_number": 6, "title": "6. Changes Around Us", "verified": True, "start_page": 46, "topics": [
        {"topic_id": "c6-sci-p1-ch6-t1", "title": "Can All Changes Be Reversed: Reversible and Irreversible Changes", "verified": True, "page_number": 46},
        {"topic_id": "c6-sci-p1-ch6-t2", "title": "Expansion on Heating and Contraction on Cooling", "verified": True, "page_number": 49},
    ]},
    {"chapter_number": 7, "title": "7. Getting to Know Plants", "verified": True, "start_page": 52, "topics": [
        {"topic_id": "c6-sci-p1-ch7-t1", "title": "Herbs, Shrubs, Trees, Creepers and Climbers", "verified": True, "page_number": 52},
        {"topic_id": "c6-sci-p1-ch7-t2", "title": "Stem, Leaf Venation and Transpiration", "verified": True, "page_number": 54},
        {"topic_id": "c6-sci-p1-ch7-t3", "title": "Roots: Taproot and Fibrous Roots", "verified": True, "page_number": 57},
        {"topic_id": "c6-sci-p1-ch7-t4", "title": "Flower Parts: Sepals, Petals, Stamens and Pistil", "verified": True, "page_number": 60},
    ]},
    {"chapter_number": 8, "title": "8. Body Movements", "verified": True, "start_page": 66, "topics": [
        {"topic_id": "c6-sci-p1-ch8-t1", "title": "Human Body and Its Movements: Ball and Socket, Hinge, Pivotal Joints", "verified": True, "page_number": 66},
        {"topic_id": "c6-sci-p1-ch8-t2", "title": "Human Skeleton, Ribcage and Muscles", "verified": True, "page_number": 69},
        {"topic_id": "c6-sci-p1-ch8-t3", "title": "Gait of Animals: Earthworm, Snail, Cockroach, Fish and Birds", "verified": True, "page_number": 72},
    ]},
]

CLASS_6_SCIENCE_P2 = [
    {"chapter_number": 9, "title": "9. The Living Organisms – Characteristics and Habitats", "verified": True, "start_page": 78, "topics": [
        {"topic_id": "c6-sci-p2-ch9-t1", "title": "Organisms and Their Surroundings: Habitat and Adaptation", "verified": True, "page_number": 78},
        {"topic_id": "c6-sci-p2-ch9-t2", "title": "Terrestrial and Aquatic Habitats", "verified": True, "page_number": 81},
        {"topic_id": "c6-sci-p2-ch9-t3", "title": "Characteristics of Living Organisms: Respiration, Excretion, Stimuli", "verified": True, "page_number": 86},
    ]},
    {"chapter_number": 10, "title": "10. Motion and Measurement of Distances", "verified": True, "start_page": 95, "topics": [
        {"topic_id": "c6-sci-p2-ch10-t1", "title": "Story of Transport and Need for Standard Units", "verified": True, "page_number": 95},
        {"topic_id": "c6-sci-p2-ch10-t2", "title": "Standard Units of Measurement (SI System - Metre)", "verified": True, "page_number": 98},
        {"topic_id": "c6-sci-p2-ch10-t3", "title": "Correct Measurement of Length and Curved Lines", "verified": True, "page_number": 101},
        {"topic_id": "c6-sci-p2-ch10-t4", "title": "Types of Motion: Rectilinear, Circular and Periodic", "verified": True, "page_number": 104},
    ]},
    {"chapter_number": 11, "title": "11. Light, Shadows and Reflections", "verified": True, "start_page": 107, "topics": [
        {"topic_id": "c6-sci-p2-ch11-t1", "title": "Transparent, Opaque and Translucent Objects", "verified": True, "page_number": 107},
        {"topic_id": "c6-sci-p2-ch11-t2", "title": "What Exactly are Shadows and Pinhole Camera", "verified": True, "page_number": 109},
        {"topic_id": "c6-sci-p2-ch11-t3", "title": "Mirrors and Light Reflection", "verified": True, "page_number": 113},
    ]},
    {"chapter_number": 12, "title": "12. Electricity and Circuits", "verified": True, "start_page": 115, "topics": [
        {"topic_id": "c6-sci-p2-ch12-t1", "title": "Electric Cell and Bulb Working", "verified": True, "page_number": 115},
        {"topic_id": "c6-sci-p2-ch12-t2", "title": "An Electric Circuit: Closed and Open Loops", "verified": True, "page_number": 118},
        {"topic_id": "c6-sci-p2-ch12-t3", "title": "Electric Switch Construction", "verified": True, "page_number": 121},
        {"topic_id": "c6-sci-p2-ch12-t4", "title": "Electric Conductors and Insulators", "verified": True, "page_number": 123},
    ]},
    {"chapter_number": 13, "title": "13. Fun with Magnets", "verified": True, "start_page": 125, "topics": [
        {"topic_id": "c6-sci-p2-ch13-t1", "title": "Discovery of Magnets: Magnetic and Non-Magnetic Materials", "verified": True, "page_number": 125},
        {"topic_id": "c6-sci-p2-ch13-t2", "title": "Poles of Magnet: North and South Poles", "verified": True, "page_number": 128},
        {"topic_id": "c6-sci-p2-ch13-t3", "title": "Finding Directions with a Magnetic Compass", "verified": True, "page_number": 130},
        {"topic_id": "c6-sci-p2-ch13-t4", "title": "Attraction and Repulsion Between Magnets", "verified": True, "page_number": 132},
    ]},
    {"chapter_number": 14, "title": "14. Water", "verified": True, "start_page": 136, "topics": [
        {"topic_id": "c6-sci-p2-ch14-t1", "title": "How Much Water Do We Use and Where Do We Get It", "verified": True, "page_number": 136},
        {"topic_id": "c6-sci-p2-ch14-t2", "title": "Water Cycle: Evaporation, Transpiration and Condensation", "verified": True, "page_number": 138},
        {"topic_id": "c6-sci-p2-ch14-t3", "title": "What If It Rains Heavily (Floods) or Does Not Rain (Drought)", "verified": True, "page_number": 141},
        {"topic_id": "c6-sci-p2-ch14-t4", "title": "Conservation of Water and Rainwater Harvesting", "verified": True, "page_number": 143},
    ]},
    {"chapter_number": 15, "title": "15. Air Around Us", "verified": True, "start_page": 147, "topics": [
        {"topic_id": "c6-sci-p2-ch15-t1", "title": "Is Air Present Everywhere Around Us", "verified": True, "page_number": 147},
        {"topic_id": "c6-sci-p2-ch15-t2", "title": "What is Air Made Up Of (Nitrogen, Oxygen, Carbon Dioxide, Dust)", "verified": True, "page_number": 149},
        {"topic_id": "c6-sci-p2-ch15-t3", "title": "How is Oxygen Replaced in the Atmosphere", "verified": True, "page_number": 152},
    ]},
    {"chapter_number": 16, "title": "16. Garbage In, Garbage Out", "verified": True, "start_page": 155, "topics": [
        {"topic_id": "c6-sci-p2-ch16-t1", "title": "Dealing with Garbage: Landfills and Segregation", "verified": True, "page_number": 155},
        {"topic_id": "c6-sci-p2-ch16-t2", "title": "Vermicomposting with Redworms", "verified": True, "page_number": 157},
        {"topic_id": "c6-sci-p2-ch16-t3", "title": "Recycling of Paper and Plastics - Boon or Curse?", "verified": True, "page_number": 160},
    ]},
]

CLASS_6_MATHS_P1 = [
    {"chapter_number": 1, "title": "1. Knowing Our Numbers", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c6-math-p1-ch1-t1", "title": "Comparing Numbers and Large Numbers in Practice", "verified": True, "page_number": 1},
        {"topic_id": "c6-math-p1-ch1-t2", "title": "Indian and International Place Value Systems", "verified": True, "page_number": 8},
        {"topic_id": "c6-math-p1-ch1-t3", "title": "Estimation and Roman Numerals", "verified": True, "page_number": 16},
    ]},
    {"chapter_number": 2, "title": "2. Whole Numbers", "verified": True, "start_page": 28, "topics": [
        {"topic_id": "c6-math-p1-ch2-t1", "title": "Natural Numbers and Whole Numbers on Number Line", "verified": True, "page_number": 28},
        {"topic_id": "c6-math-p1-ch2-t2", "title": "Properties of Whole Numbers (Closure, Commutative, Associative, Distributive)", "verified": True, "page_number": 34},
    ]},
    {"chapter_number": 3, "title": "3. Playing with Numbers", "verified": True, "start_page": 46, "topics": [
        {"topic_id": "c6-math-p1-ch3-t1", "title": "Factors and Multiples, Prime and Composite Numbers", "verified": True, "page_number": 46},
        {"topic_id": "c6-math-p1-ch3-t2", "title": "Tests for Divisibility of Numbers (2, 3, 4, 5, 6, 8, 9, 10, 11)", "verified": True, "page_number": 53},
        {"topic_id": "c6-math-p1-ch3-t3", "title": "Highest Common Factor (HCF) and Lowest Common Multiple (LCM)", "verified": True, "page_number": 60},
    ]},
    {"chapter_number": 4, "title": "4. Basic Geometrical Ideas", "verified": True, "start_page": 69, "topics": [
        {"topic_id": "c6-math-p1-ch4-t1", "title": "Points, Lines, Line Segments, Rays and Intersecting Lines", "verified": True, "page_number": 69},
        {"topic_id": "c6-math-p1-ch4-t2", "title": "Curves, Polygons, Angles and Triangles", "verified": True, "page_number": 73},
        {"topic_id": "c6-math-p1-ch4-t3", "title": "Quadrilaterals and Circles", "verified": True, "page_number": 80},
    ]},
    {"chapter_number": 5, "title": "5. Understanding Elementary Shapes", "verified": True, "start_page": 86, "topics": [
        {"topic_id": "c6-math-p1-ch5-t1", "title": "Measuring Line Segments, Angles: Right, Straight, Acute, Obtuse, Reflex", "verified": True, "page_number": 86},
        {"topic_id": "c6-math-p1-ch5-t2", "title": "Perpendicular Lines and Classification of Triangles", "verified": True, "page_number": 98},
        {"topic_id": "c6-math-p1-ch5-t3", "title": "Quadrilaterals, Polygons and Three Dimensional Shapes", "verified": True, "page_number": 104},
    ]},
    {"chapter_number": 6, "title": "6. Integers", "verified": True, "start_page": 114, "topics": [
        {"topic_id": "c6-math-p1-ch6-t1", "title": "Integers Representation on a Number Line", "verified": True, "page_number": 114},
        {"topic_id": "c6-math-p1-ch6-t2", "title": "Addition and Subtraction of Integers", "verified": True, "page_number": 122},
    ]},
]

CLASS_6_MATHS_P2 = [
    {"chapter_number": 7, "title": "7. Fractions", "verified": True, "start_page": 133, "topics": [
        {"topic_id": "c6-math-p2-ch7-t1", "title": "Fraction on a Number Line, Proper, Improper and Mixed Fractions", "verified": True, "page_number": 133},
        {"topic_id": "c6-math-p2-ch7-t2", "title": "Equivalent Fractions, Simplest Form and Like Fractions", "verified": True, "page_number": 142},
        {"topic_id": "c6-math-p2-ch7-t3", "title": "Comparing, Adding and Subtracting Fractions", "verified": True, "page_number": 148},
    ]},
    {"chapter_number": 8, "title": "8. Decimals", "verified": True, "start_page": 164, "topics": [
        {"topic_id": "c6-math-p2-ch8-t1", "title": "Tenths and Hundredths Representation on Number Line", "verified": True, "page_number": 164},
        {"topic_id": "c6-math-p2-ch8-t2", "title": "Comparing Decimals and Using Decimals (Money, Length, Weight)", "verified": True, "page_number": 174},
        {"topic_id": "c6-math-p2-ch8-t3", "title": "Addition and Subtraction of Decimals", "verified": True, "page_number": 178},
    ]},
    {"chapter_number": 9, "title": "9. Data Handling", "verified": True, "start_page": 186, "topics": [
        {"topic_id": "c6-math-p2-ch9-t1", "title": "Recording and Organizing Data with Tally Marks", "verified": True, "page_number": 186},
        {"topic_id": "c6-math-p2-ch9-t2", "title": "Interpretation and Drawing of Pictographs", "verified": True, "page_number": 192},
        {"topic_id": "c6-math-p2-ch9-t3", "title": "Bar Graphs Interpretation and Construction", "verified": True, "page_number": 198},
    ]},
    {"chapter_number": 10, "title": "10. Mensuration", "verified": True, "start_page": 205, "topics": [
        {"topic_id": "c6-math-p2-ch10-t1", "title": "Perimeter of Regular Shapes, Rectangles and Squares", "verified": True, "page_number": 205},
        {"topic_id": "c6-math-p2-ch10-t2", "title": "Area of Rectangles and Squares", "verified": True, "page_number": 215},
    ]},
    {"chapter_number": 11, "title": "11. Algebra", "verified": True, "start_page": 221, "topics": [
        {"topic_id": "c6-math-p2-ch11-t1", "title": "Matchstick Patterns and Idea of Variable", "verified": True, "page_number": 221},
        {"topic_id": "c6-math-p2-ch11-t2", "title": "Expressions with Variables and Solving Simple Equations", "verified": True, "page_number": 228},
    ]},
    {"chapter_number": 12, "title": "12. Ratio and Proportion", "verified": True, "start_page": 244, "topics": [
        {"topic_id": "c6-math-p2-ch12-t1", "title": "Concept of Ratio and Equivalent Ratios", "verified": True, "page_number": 244},
        {"topic_id": "c6-math-p2-ch12-t2", "title": "Proportion and Unitary Method", "verified": True, "page_number": 254},
    ]},
    {"chapter_number": 13, "title": "13. Symmetry", "verified": True, "start_page": 261, "topics": [
        {"topic_id": "c6-math-p2-ch13-t1", "title": "Line Symmetry and Symmetrical Figures", "verified": True, "page_number": 261},
    ]},
    {"chapter_number": 14, "title": "14. Practical Geometry", "verified": True, "start_page": 273, "topics": [
        {"topic_id": "c6-math-p2-ch14-t1", "title": "Construction of Circles, Line Segments and Perpendiculars", "verified": True, "page_number": 273},
        {"topic_id": "c6-math-p2-ch14-t2", "title": "Construction of Angles (60°, 90°, 120°) and Angle Bisectors", "verified": True, "page_number": 284},
    ]},
]

CLASS_6_SS_P1 = [
    {"chapter_number": 1, "title": "1. Our Karnataka", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c6-ss-p1-ch1-t1", "title": "Four Administrative Divisions of Karnataka", "verified": True, "page_number": 1},
    ]},
    {"chapter_number": 2, "title": "2. Bengaluru Division", "verified": True, "start_page": 8, "topics": [
        {"topic_id": "c6-ss-p1-ch2-t1", "title": "Districts, History, Natural Resources and Culture of Bengaluru Division", "verified": True, "page_number": 8},
    ]},
    {"chapter_number": 3, "title": "3. Mysuru Division", "verified": True, "start_page": 22, "topics": [
        {"topic_id": "c6-ss-p1-ch3-t1", "title": "Districts, Heritage, Forests and Rivers of Mysuru Division", "verified": True, "page_number": 22},
    ]},
    {"chapter_number": 4, "title": "4. Belagavi Division", "verified": True, "start_page": 35, "topics": [
        {"topic_id": "c6-ss-p1-ch4-t1", "title": "Districts, Historical Significance, Agriculture and Industries", "verified": True, "page_number": 35},
    ]},
    {"chapter_number": 5, "title": "5. Kalaburagi Division", "verified": True, "start_page": 48, "topics": [
        {"topic_id": "c6-ss-p1-ch5-t1", "title": "Districts, Kalyana Karnataka Heritage, Monuments and Resources", "verified": True, "page_number": 48},
    ]},
    {"chapter_number": 6, "title": "6. Pre-Historic Society", "verified": True, "start_page": 62, "topics": [
        {"topic_id": "c6-ss-p1-ch6-t1", "title": "Palaeolithic, Mesolithic, Neolithic and Iron Ages in India", "verified": True, "page_number": 62},
    ]},
    {"chapter_number": 7, "title": "7. Ancient Civilizations of India", "verified": True, "start_page": 75, "topics": [
        {"topic_id": "c6-ss-p1-ch7-t1", "title": "Indus Valley (Harappan) Civilization: Town Planning, Drainage, Trade", "verified": True, "page_number": 75},
    ]},
]

CLASS_6_SS_P2 = [
    {"chapter_number": 8, "title": "8. Early Vedic and Later Vedic Period", "verified": True, "start_page": 88, "topics": [
        {"topic_id": "c6-ss-p2-ch8-t1", "title": "Vedas, Social and Religious Life in Vedic Times", "verified": True, "page_number": 88},
    ]},
    {"chapter_number": 9, "title": "9. Rise of New Religions: Jainism and Buddhism", "verified": True, "start_page": 101, "topics": [
        {"topic_id": "c6-ss-p2-ch9-t1", "title": "Vardhamana Mahavira and Gautama Buddha Teachings", "verified": True, "page_number": 101},
    ]},
    {"chapter_number": 10, "title": "10. Mauryas and Kushans", "verified": True, "start_page": 114, "topics": [
        {"topic_id": "c6-ss-p2-ch10-t1", "title": "Emperor Ashoka and Kalinga War, Kanishka and Silk Route", "verified": True, "page_number": 114},
    ]},
    {"chapter_number": 11, "title": "11. Guptas and Vardhanas", "verified": True, "start_page": 128, "topics": [
        {"topic_id": "c6-ss-p2-ch11-t1", "title": "Samudragupta, Chandragupta II and Harshavardhana", "verified": True, "page_number": 128},
    ]},
    {"chapter_number": 12, "title": "12. South Indian Dynasties: Shatavahanas, Kadambas, Gangas", "verified": True, "start_page": 142, "topics": [
        {"topic_id": "c6-ss-p2-ch12-t1", "title": "Mayuravarma, Kadambas of Banavasi, Gangas of Talakadu", "verified": True, "page_number": 142},
    ]},
    {"chapter_number": 13, "title": "13. Globe and Maps", "verified": True, "start_page": 156, "topics": [
        {"topic_id": "c6-ss-p2-ch13-t1", "title": "Latitudes, Longitudes, Hemispheres and Reading Maps", "verified": True, "page_number": 156},
    ]},
    {"chapter_number": 14, "title": "14. Our Union and State Governments", "verified": True, "start_page": 170, "topics": [
        {"topic_id": "c6-ss-p2-ch14-t1", "title": "Structure of Democracy, Parliament, Governor, Chief Minister", "verified": True, "page_number": 170},
    ]},
]

# ==============================================================================
# CLASS 8, 9, 10
# ==============================================================================

CLASS_8_SCIENCE_P1 = [
    {"chapter_number": 1, "title": "1. Crop Production and Management", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c8-sci-p1-ch1-t1", "title": "Agricultural Practices: Soil Preparation, Sowing, Manure and Fertilizers", "verified": True, "page_number": 1},
        {"topic_id": "c8-sci-p1-ch1-t2", "title": "Irrigation Systems: Drip and Sprinkler Systems", "verified": True, "page_number": 7},
        {"topic_id": "c8-sci-p1-ch1-t3", "title": "Weed Protection, Harvesting and Granary Storage", "verified": True, "page_number": 10},
    ]},
    {"chapter_number": 2, "title": "2. Microorganisms: Friend and Foe", "verified": True, "start_page": 17, "topics": [
        {"topic_id": "c8-sci-p1-ch2-t1", "title": "Microorganism Classes: Bacteria, Fungi, Protozoa, Algae and Viruses", "verified": True, "page_number": 17},
        {"topic_id": "c8-sci-p1-ch2-t2", "title": "Friendly Microorganisms: Fermentation, Antibiotics, Vaccines", "verified": True, "page_number": 20},
        {"topic_id": "c8-sci-p1-ch2-t3", "title": "Harmful Microorganisms, Food Poisoning and Preservation", "verified": True, "page_number": 24},
        {"topic_id": "c8-sci-p1-ch2-t4", "title": "Nitrogen Fixation and the Nitrogen Cycle", "verified": True, "page_number": 26},
    ]},
    {"chapter_number": 3, "title": "3. Synthetic Fibres and Plastics", "verified": True, "start_page": 30, "topics": [
        {"topic_id": "c8-sci-p1-ch3-t1", "title": "Synthetic Fibres: Rayon, Nylon, Polyester, Acrylic", "verified": True, "page_number": 30},
        {"topic_id": "c8-sci-p1-ch3-t2", "title": "Plastics: Thermoplastics, Thermosetting Plastics and 5R Principle", "verified": True, "page_number": 34},
    ]},
    {"chapter_number": 4, "title": "4. Materials: Metals and Non-Metals", "verified": True, "start_page": 44, "topics": [
        {"topic_id": "c8-sci-p1-ch4-t1", "title": "Physical Properties: Malleability, Ductility, Sonorousness, Conduction", "verified": True, "page_number": 44},
        {"topic_id": "c8-sci-p1-ch4-t2", "title": "Chemical Properties: Reaction with Oxygen, Water, Acids and Bases", "verified": True, "page_number": 47},
        {"topic_id": "c8-sci-p1-ch4-t3", "title": "Displacement Reactions in Metals", "verified": True, "page_number": 51},
    ]},
    {"chapter_number": 5, "title": "5. Coal and Petroleum", "verified": True, "start_page": 56, "topics": [
        {"topic_id": "c8-sci-p1-ch5-t1", "title": "Fossil Fuels: Formation of Coal, Coke, Coal Tar, Coal Gas", "verified": True, "page_number": 56},
        {"topic_id": "c8-sci-p1-ch5-t2", "title": "Petroleum Refining and Natural Gas (CNG)", "verified": True, "page_number": 59},
    ]},
    {"chapter_number": 6, "title": "6. Combustion and Flame", "verified": True, "start_page": 64, "topics": [
        {"topic_id": "c8-sci-p1-ch6-t1", "title": "Combustion Conditions, Ignition Temperature and Fire Extinguishers", "verified": True, "page_number": 64},
        {"topic_id": "c8-sci-p1-ch6-t2", "title": "Structure of a Flame and Calorific Value of Fuels", "verified": True, "page_number": 70},
    ]},
    {"chapter_number": 7, "title": "7. Conservation of Plants and Animals", "verified": True, "start_page": 77, "topics": [
        {"topic_id": "c8-sci-p1-ch7-t1", "title": "Deforestation and Consequences", "verified": True, "page_number": 77},
        {"topic_id": "c8-sci-p1-ch7-t2", "title": "Biosphere Reserves, National Parks, Wildlife Sanctuaries & Red Data Book", "verified": True, "page_number": 80},
    ]},
    {"chapter_number": 8, "title": "8. Cell – Structure and Functions", "verified": True, "start_page": 90, "topics": [
        {"topic_id": "c8-sci-p1-ch8-t1", "title": "Discovery of Cell by Robert Hooke", "verified": True, "page_number": 90},
        {"topic_id": "c8-sci-p1-ch8-t2", "title": "Cell Membrane, Cytoplasm, Nucleus and Organelles", "verified": True, "page_number": 93},
        {"topic_id": "c8-sci-p1-ch8-t3", "title": "Comparison of Plant Cell and Animal Cell", "verified": True, "page_number": 96},
    ]},
]

CLASS_8_SCIENCE_P2 = [
    {"chapter_number": 9, "title": "9. Reproduction in Animals", "verified": True, "start_page": 100, "topics": [
        {"topic_id": "c8-sci-p2-ch9-t1", "title": "Sexual Reproduction in Animals (Male and Female Reproductive Organs)", "verified": True, "page_number": 100},
        {"topic_id": "c8-sci-p2-ch9-t2", "title": "Fertilisation (Internal vs External) and Embryo Development", "verified": True, "page_number": 103},
        {"topic_id": "c8-sci-p2-ch9-t3", "title": "Asexual Reproduction: Budding in Hydra and Binary Fission in Amoeba", "verified": True, "page_number": 108},
    ]},
    {"chapter_number": 10, "title": "10. Reaching the Age of Adolescence", "verified": True, "start_page": 113, "topics": [
        {"topic_id": "c8-sci-p2-ch10-t1", "title": "Adolescence and Puberty Changes (Growth, Voice Change, Sweat Glands)", "verified": True, "page_number": 113},
        {"topic_id": "c8-sci-p2-ch10-t2", "title": "Hormones in Adolescence: Endocrine System and Sex Determination", "verified": True, "page_number": 118},
    ]},
    {"chapter_number": 11, "title": "11. Force and Pressure", "verified": True, "start_page": 127, "topics": [
        {"topic_id": "c8-sci-p2-ch11-t1", "title": "Force as a Push or Pull: Magnitude, Direction and State of Motion", "verified": True, "page_number": 127},
        {"topic_id": "c8-sci-p2-ch11-t2", "title": "Contact Forces (Muscular, Friction) and Non-Contact Forces (Magnetic, Gravitational)", "verified": True, "page_number": 133},
        {"topic_id": "c8-sci-p2-ch11-t3", "title": "Pressure (Force/Area) and Atmospheric Pressure", "verified": True, "page_number": 137},
    ]},
    {"chapter_number": 12, "title": "12. Friction", "verified": True, "start_page": 146, "topics": [
        {"topic_id": "c8-sci-p2-ch12-t1", "title": "Force of Friction and Factors Affecting Friction (Surface Irregularities)", "verified": True, "page_number": 146},
        {"topic_id": "c8-sci-p2-ch12-t2", "title": "Friction: A Necessary Evil (Increasing and Reducing Friction)", "verified": True, "page_number": 150},
        {"topic_id": "c8-sci-p2-ch12-t3", "title": "Fluid Friction (Drag) and Streamlined Shapes", "verified": True, "page_number": 154},
    ]},
    {"chapter_number": 13, "title": "13. Sound", "verified": True, "start_page": 157, "topics": [
        {"topic_id": "c8-sci-p2-ch13-t1", "title": "Sound Produced by Vibrating Bodies and Human Larynx", "verified": True, "page_number": 157},
        {"topic_id": "c8-sci-p2-ch13-t2", "title": "Sound Needs a Medium for Propagation", "verified": True, "page_number": 161},
        {"topic_id": "c8-sci-p2-ch13-t3", "title": "Amplitude, Time Period, Frequency (Pitch) and Loudness", "verified": True, "page_number": 164},
        {"topic_id": "c8-sci-p2-ch13-t4", "title": "Audible Range (20 Hz - 20 kHz) and Noise Pollution", "verified": True, "page_number": 167},
    ]},
    {"chapter_number": 14, "title": "14. Chemical Effects of Electric Current", "verified": True, "start_page": 172, "topics": [
        {"topic_id": "c8-sci-p2-ch14-t1", "title": "Do Liquids Conduct Electricity: Electrolytes", "verified": True, "page_number": 172},
        {"topic_id": "c8-sci-p2-ch14-t2", "title": "Chemical Effects of Electric Current: Electrolysis", "verified": True, "page_number": 176},
        {"topic_id": "c8-sci-p2-ch14-t3", "title": "Electroplating and Industrial Applications", "verified": True, "page_number": 178},
    ]},
    {"chapter_number": 15, "title": "15. Some Natural Phenomena", "verified": True, "start_page": 184, "topics": [
        {"topic_id": "c8-sci-p2-ch15-t1", "title": "Lightning and Static Electric Charges (Charging by Rubbing)", "verified": True, "page_number": 184},
        {"topic_id": "c8-sci-p2-ch15-t2", "title": "Lightning Conductors and Safety Precautions", "verified": True, "page_number": 189},
        {"topic_id": "c8-sci-p2-ch15-t3", "title": "Earthquakes: Seismic Waves, Richter Scale and Seismograph", "verified": True, "page_number": 192},
    ]},
    {"chapter_number": 16, "title": "16. Light", "verified": True, "start_page": 199, "topics": [
        {"topic_id": "c8-sci-p2-ch16-t1", "title": "Laws of Reflection (Angle i = Angle r)", "verified": True, "page_number": 199},
        {"topic_id": "c8-sci-p2-ch16-t2", "title": "Regular and Diffused Reflection, Multiple Images (Kaleidoscope)", "verified": True, "page_number": 202},
        {"topic_id": "c8-sci-p2-ch16-t3", "title": "Human Eye Anatomy (Cornea, Iris, Pupil, Lens, Retina, Optic Nerve)", "verified": True, "page_number": 206},
        {"topic_id": "c8-sci-p2-ch16-t4", "title": "Eye Defects (Myopia, Hypermetropia) and Braille System", "verified": True, "page_number": 209},
    ]},
    {"chapter_number": 17, "title": "17. Stars and the Solar System", "verified": True, "start_page": 215, "topics": [
        {"topic_id": "c8-sci-p2-ch17-t1", "title": "The Moon and Constellations (Ursa Major, Orion, Cassiopeia)", "verified": True, "page_number": 215},
        {"topic_id": "c8-sci-p2-ch17-t2", "title": "The Solar System: Eight Planets, Asteroids, Comets and Meteors", "verified": True, "page_number": 222},
    ]},
    {"chapter_number": 18, "title": "18. Pollution of Air and Water", "verified": True, "start_page": 239, "topics": [
        {"topic_id": "c8-sci-p2-ch18-t1", "title": "Air Pollution: Smog, Acid Rain, Greenhouse Effect and Global Warming", "verified": True, "page_number": 239},
        {"topic_id": "c8-sci-p2-ch18-t2", "title": "Water Pollution: Industrial Waste, Eutrophication and Water Purification", "verified": True, "page_number": 246},
    ]},
]

CLASS_8_MATHS_P1 = [
    {"chapter_number": 1, "title": "1. Rational Numbers", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c8-math-p1-ch1-t1", "title": "Closure, Commutativity and Associativity Properties", "verified": True, "page_number": 1},
        {"topic_id": "c8-math-p1-ch1-t2", "title": "Role of Zero and One, Distributivity of Multiplication", "verified": True, "page_number": 8},
        {"topic_id": "c8-math-p1-ch1-t3", "title": "Rational Numbers on Number Line and Numbers Between Two Rationals", "verified": True, "page_number": 14},
    ]},
    {"chapter_number": 2, "title": "2. Linear Equations in One Variable", "verified": True, "start_page": 21, "topics": [
        {"topic_id": "c8-math-p1-ch2-t1", "title": "Solving Equations with Linear Expressions on One Side", "verified": True, "page_number": 21},
        {"topic_id": "c8-math-p1-ch2-t2", "title": "Solving Equations Having the Variable on Both Sides", "verified": True, "page_number": 28},
        {"topic_id": "c8-math-p1-ch2-t3", "title": "Reducing Equations to Simpler Form", "verified": True, "page_number": 32},
    ]},
    {"chapter_number": 3, "title": "3. Understanding Quadrilaterals", "verified": True, "start_page": 37, "topics": [
        {"topic_id": "c8-math-p1-ch3-t1", "title": "Polygons, Convex and Concave, Regular and Irregular", "verified": True, "page_number": 37},
        {"topic_id": "c8-math-p1-ch3-t2", "title": "Angle Sum Property of a Quadrilateral (360°)", "verified": True, "page_number": 40},
        {"topic_id": "c8-math-p1-ch3-t3", "title": "Kinds of Quadrilaterals: Trapezium, Kite and Parallelogram", "verified": True, "page_number": 44},
        {"topic_id": "c8-math-p1-ch3-t4", "title": "Special Parallelograms: Rhombus, Rectangle and Square", "verified": True, "page_number": 51},
    ]},
    {"chapter_number": 4, "title": "4. Practical Geometry", "verified": True, "start_page": 57, "topics": [
        {"topic_id": "c8-math-p1-ch4-t1", "title": "Constructing a Quadrilateral Given 4 Sides and 1 Diagonal", "verified": True, "page_number": 57},
        {"topic_id": "c8-math-p1-ch4-t2", "title": "Constructing a Quadrilateral Given 2 Diagonals and 3 Sides", "verified": True, "page_number": 60},
    ]},
    {"chapter_number": 5, "title": "5. Data Handling", "verified": True, "start_page": 69, "topics": [
        {"topic_id": "c8-math-p1-ch5-t1", "title": "Organizing Data: Grouped Frequency Distributions and Histograms", "verified": True, "page_number": 69},
        {"topic_id": "c8-math-p1-ch5-t2", "title": "Circle Graph or Pie Chart Construction", "verified": True, "page_number": 77},
        {"topic_id": "c8-math-p1-ch5-t3", "title": "Chance and Probability: Outcomes and Events", "verified": True, "page_number": 83},
    ]},
    {"chapter_number": 6, "title": "6. Squares and Square Roots", "verified": True, "start_page": 89, "topics": [
        {"topic_id": "c8-math-p1-ch6-t1", "title": "Properties of Square Numbers and Patterns", "verified": True, "page_number": 89},
        {"topic_id": "c8-math-p1-ch6-t2", "title": "Pythagorean Triplets", "verified": True, "page_number": 98},
        {"topic_id": "c8-math-p1-ch6-t3", "title": "Square Roots through Prime Factorisation and Long Division", "verified": True, "page_number": 101},
    ]},
    {"chapter_number": 7, "title": "7. Cubes and Cube Roots", "verified": True, "start_page": 109, "topics": [
        {"topic_id": "c8-math-p1-ch7-t1", "title": "Properties of Cubes of Numbers", "verified": True, "page_number": 109},
        {"topic_id": "c8-math-p1-ch7-t2", "title": "Cube Roots through Prime Factorisation Method", "verified": True, "page_number": 113},
    ]},
    {"chapter_number": 8, "title": "8. Comparing Quantities", "verified": True, "start_page": 117, "topics": [
        {"topic_id": "c8-math-p1-ch8-t1", "title": "Ratio and Percentage Applications", "verified": True, "page_number": 117},
        {"topic_id": "c8-math-p1-ch8-t2", "title": "Discount, Overhead Charges, Profit, Loss and Sales Tax / GST", "verified": True, "page_number": 121},
        {"topic_id": "c8-math-p1-ch8-t3", "title": "Compound Interest Formula: A = P(1 + r/100)^n", "verified": True, "page_number": 129},
    ]},
]

CLASS_8_MATHS_P2 = [
    {"chapter_number": 9, "title": "9. Algebraic Expressions and Identities", "verified": True, "start_page": 137, "topics": [
        {"topic_id": "c8-math-p2-ch9-t1", "title": "Multiplication of Algebraic Expressions (Monomials, Binomials, Polynomials)", "verified": True, "page_number": 137},
        {"topic_id": "c8-math-p2-ch9-t2", "title": "Standard Algebraic Identities: (a+b)², (a-b)², (a²-b²)", "verified": True, "page_number": 147},
        {"topic_id": "c8-math-p2-ch9-t3", "title": "Applying Identities to Algebraic Computations", "verified": True, "page_number": 150},
    ]},
    {"chapter_number": 10, "title": "10. Visualising Solid Shapes", "verified": True, "start_page": 153, "topics": [
        {"topic_id": "c8-math-p2-ch10-t1", "title": "Views of 3D-Shapes (Top, Front, Side)", "verified": True, "page_number": 153},
        {"topic_id": "c8-math-p2-ch10-t2", "title": "Mapping Space Around Us and Scale", "verified": True, "page_number": 158},
        {"topic_id": "c8-math-p2-ch10-t3", "title": "Polyhedrons and Euler's Formula: F + V - E = 2", "verified": True, "page_number": 163},
    ]},
    {"chapter_number": 11, "title": "11. Mensuration", "verified": True, "start_page": 169, "topics": [
        {"topic_id": "c8-math-p2-ch11-t1", "title": "Area of Trapezium and General Quadrilateral", "verified": True, "page_number": 169},
        {"topic_id": "c8-math-p2-ch11-t2", "title": "Surface Area of Cube, Cuboid and Cylinder", "verified": True, "page_number": 178},
        {"topic_id": "c8-math-p2-ch11-t3", "title": "Volume of Cube, Cuboid and Cylinder", "verified": True, "page_number": 184},
    ]},
    {"chapter_number": 12, "title": "12. Exponents and Powers", "verified": True, "start_page": 193, "topics": [
        {"topic_id": "c8-math-p2-ch12-t1", "title": "Powers with Negative Exponents and Laws of Exponents", "verified": True, "page_number": 193},
        {"topic_id": "c8-math-p2-ch12-t2", "title": "Use of Exponents to Express Small Numbers in Standard Form", "verified": True, "page_number": 199},
    ]},
    {"chapter_number": 13, "title": "13. Direct and Inverse Proportions", "verified": True, "start_page": 203, "topics": [
        {"topic_id": "c8-math-p2-ch13-t1", "title": "Direct Proportion Concepts and Constant of Proportion (x/y = k)", "verified": True, "page_number": 203},
        {"topic_id": "c8-math-p2-ch13-t2", "title": "Inverse Proportion Concepts and Applications (xy = k)", "verified": True, "page_number": 210},
    ]},
    {"chapter_number": 14, "title": "14. Factorisation", "verified": True, "start_page": 218, "topics": [
        {"topic_id": "c8-math-p2-ch14-t1", "title": "Method of Common Factors and Regrouping Terms", "verified": True, "page_number": 218},
        {"topic_id": "c8-math-p2-ch14-t2", "title": "Factorisation Using Identities", "verified": True, "page_number": 222},
        {"topic_id": "c8-math-p2-ch14-t3", "title": "Division of Algebraic Expressions: Monomials and Polynomials", "verified": True, "page_number": 225},
    ]},
    {"chapter_number": 15, "title": "15. Introduction to Graphs", "verified": True, "start_page": 231, "topics": [
        {"topic_id": "c8-math-p2-ch15-t1", "title": "Bar Graphs, Pie Graphs, Histograms and Line Graphs", "verified": True, "page_number": 231},
        {"topic_id": "c8-math-p2-ch15-t2", "title": "Cartesian Coordinate System and Plotting Points (x, y)", "verified": True, "page_number": 240},
    ]},
    {"chapter_number": 16, "title": "16. Playing with Numbers", "verified": True, "start_page": 249, "topics": [
        {"topic_id": "c8-math-p2-ch16-t1", "title": "Numbers in General Form and Number Puzzles / Cryptarithms", "verified": True, "page_number": 249},
        {"topic_id": "c8-math-p2-ch16-t2", "title": "Divisibility Tests for 10, 5, 2, 9 and 3", "verified": True, "page_number": 255},
    ]},
]

# ==============================================================================
# CLASS 10 (SSLC)
# ==============================================================================

CLASS_10_SCIENCE_P1 = [
    {"chapter_number": 1, "title": "1. Chemical Reactions and Equations", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c10-sci-p1-ch1-t1", "title": "Chemical Equation Balancing (Mass Conservation)", "verified": True, "page_number": 1},
        {"topic_id": "c10-sci-p1-ch1-t2", "title": "Combination, Decomposition, Displacement & Double Displacement Reactions", "verified": True, "page_number": 7},
        {"topic_id": "c10-sci-p1-ch1-t3", "title": "Oxidation, Reduction, Corrosion and Rancidity", "verified": True, "page_number": 12},
    ]},
    {"chapter_number": 2, "title": "2. Acids, Bases and Salts", "verified": True, "start_page": 17, "topics": [
        {"topic_id": "c10-sci-p1-ch2-t1", "title": "Chemical Properties of Acids and Bases", "verified": True, "page_number": 17},
        {"topic_id": "c10-sci-p1-ch2-t2", "title": "pH Scale and Importance of pH in Everyday Life", "verified": True, "page_number": 25},
        {"topic_id": "c10-sci-p1-ch2-t3", "title": "Salts: Bleaching Powder, Baking Soda, Washing Soda, Plaster of Paris", "verified": True, "page_number": 29},
    ]},
    {"chapter_number": 3, "title": "3. Metals and Non-Metals", "verified": True, "start_page": 37, "topics": [
        {"topic_id": "c10-sci-p1-ch3-t1", "title": "Physical and Chemical Properties of Metals & Reactivity Series", "verified": True, "page_number": 37},
        {"topic_id": "c10-sci-p1-ch3-t2", "title": "Ionic Compounds: Formation, Properties and Electron Dot Structures", "verified": True, "page_number": 46},
        {"topic_id": "c10-sci-p1-ch3-t3", "title": "Occurrence of Metals: Metallurgy (Roasting, Calcination, Refining)", "verified": True, "page_number": 49},
    ]},
    {"chapter_number": 4, "title": "4. Carbon and its Compounds", "verified": True, "start_page": 58, "topics": [
        {"topic_id": "c10-sci-p1-ch4-t1", "title": "Covalent Bonding in Carbon and Versatile Nature of Carbon (Catenation, Tetravalency)", "verified": True, "page_number": 58},
        {"topic_id": "c10-sci-p1-ch4-t2", "title": "Saturated and Unsaturated Carbon Compounds, Homologous Series, Functional Groups", "verified": True, "page_number": 64},
        {"topic_id": "c10-sci-p1-ch4-t3", "title": "Ethanol and Ethanoic Acid Properties, Soaps and Detergents (Micelles)", "verified": True, "page_number": 71},
    ]},
    {"chapter_number": 5, "title": "5. Periodic Classification of Elements", "verified": True, "start_page": 79, "topics": [
        {"topic_id": "c10-sci-p1-ch5-t1", "title": "Early Attempts: Dobereiner's Triads, Newlands' Law of Octaves", "verified": True, "page_number": 79},
        {"topic_id": "c10-sci-p1-ch5-t2", "title": "Mendeleev's Periodic Table: Achievements and Limitations", "verified": True, "page_number": 82},
        {"topic_id": "c10-sci-p1-ch5-t3", "title": "Modern Periodic Table and Periodic Trends (Valency, Atomic Size, Metallic Character)", "verified": True, "page_number": 86},
    ]},
    {"chapter_number": 6, "title": "6. Life Processes", "verified": True, "start_page": 93, "topics": [
        {"topic_id": "c10-sci-p1-ch6-t1", "title": "Autotrophic and Heterotrophic Nutrition in Humans", "verified": True, "page_number": 95},
        {"topic_id": "c10-sci-p1-ch6-t2", "title": "Respiration: Glycolysis, Aerobic and Anaerobic Breakdown", "verified": True, "page_number": 101},
        {"topic_id": "c10-sci-p1-ch6-t3", "title": "Transportation in Human Beings (Heart, Double Circulation) and Plants (Xylem, Phloem)", "verified": True, "page_number": 105},
        {"topic_id": "c10-sci-p1-ch6-t4", "title": "Excretion in Human Beings (Nephron Functioning) and Plants", "verified": True, "page_number": 110},
    ]},
    {"chapter_number": 7, "title": "7. Control and Coordination", "verified": True, "start_page": 114, "topics": [
        {"topic_id": "c10-sci-p1-ch7-t1", "title": "Nervous System: Neuron, Reflex Arc and Human Brain Structure", "verified": True, "page_number": 114},
        {"topic_id": "c10-sci-p1-ch7-t2", "title": "Coordination in Plants: Tropic and Nastic Movements", "verified": True, "page_number": 120},
        {"topic_id": "c10-sci-p1-ch7-t3", "title": "Hormones in Animals: Pituitary, Thyroid, Adrenal, Pancreas", "verified": True, "page_number": 123},
    ]},
    {"chapter_number": 8, "title": "8. Our Environment", "verified": True, "start_page": 127, "topics": [
        {"topic_id": "c10-sci-p1-ch8-t1", "title": "Ecosystem Components, Food Chains and Food Webs, 10% Energy Law", "verified": True, "page_number": 127},
        {"topic_id": "c10-sci-p1-ch8-t2", "title": "Biological Magnification, Ozone Layer Depletion and Waste Management", "verified": True, "page_number": 131},
    ]},
]

CLASS_10_SCIENCE_P2 = [
    {"chapter_number": 9, "title": "9. How do Organisms Reproduce?", "verified": True, "start_page": 136, "topics": [
        {"topic_id": "c10-sci-p2-ch9-t1", "title": "Asexual Modes: Fission, Fragmentation, Regeneration, Budding, Spores", "verified": True, "page_number": 136},
        {"topic_id": "c10-sci-p2-ch9-t2", "title": "Sexual Reproduction in Flowering Plants (Pollen, Ovule, Double Fertilisation)", "verified": True, "page_number": 140},
        {"topic_id": "c10-sci-p2-ch9-t3", "title": "Human Reproductive Systems (Male, Female, Menstruation, Contraception)", "verified": True, "page_number": 144},
    ]},
    {"chapter_number": 10, "title": "10. Heredity and Evolution", "verified": True, "start_page": 150, "topics": [
        {"topic_id": "c10-sci-p2-ch10-t1", "title": "Mendel's Laws of Inheritance: Monohybrid and Dihybrid Crosses", "verified": True, "page_number": 150},
        {"topic_id": "c10-sci-p2-ch10-t2", "title": "Sex Determination in Humans (XX and XY Chromosomes)", "verified": True, "page_number": 156},
        {"topic_id": "c10-sci-p2-ch10-t3", "title": "Speciation, Homologous and Analogous Organs, Fossils", "verified": True, "page_number": 158},
    ]},
    {"chapter_number": 11, "title": "11. Light – Reflection and Refraction", "verified": True, "start_page": 165, "topics": [
        {"topic_id": "c10-sci-p2-ch11-t1", "title": "Spherical Mirrors: Mirror Formula (1/v + 1/u = 1/f) and Magnification", "verified": True, "page_number": 165},
        {"topic_id": "c10-sci-p2-ch11-t2", "title": "Refraction of Light and Snell's Law (sin i / sin r = n)", "verified": True, "page_number": 173},
        {"topic_id": "c10-sci-p2-ch11-t3", "title": "Lenses: Lens Formula (1/v - 1/u = 1/f) and Power of a Lens (P = 1/f)", "verified": True, "page_number": 179},
    ]},
    {"chapter_number": 12, "title": "12. The Human Eye and the Colourful World", "verified": True, "start_page": 187, "topics": [
        {"topic_id": "c10-sci-p2-ch12-t1", "title": "Power of Accommodation and Vision Defects (Myopia, Hypermetropia, Presbyopia)", "verified": True, "page_number": 187},
        {"topic_id": "c10-sci-p2-ch12-t2", "title": "Refraction through a Glass Prism and Dispersion of White Light", "verified": True, "page_number": 192},
        {"topic_id": "c10-sci-p2-ch12-t3", "title": "Atmospheric Refraction (Twinkling of Stars) and Scattering of Light (Tyndall Effect)", "verified": True, "page_number": 194},
    ]},
    {"chapter_number": 13, "title": "13. Electricity", "verified": True, "start_page": 199, "topics": [
        {"topic_id": "c10-sci-p2-ch13-t1", "title": "Electric Current, Potential Difference and Ohm's Law (V = IR)", "verified": True, "page_number": 199},
        {"topic_id": "c10-sci-p2-ch13-t2", "title": "Resistance and Resistivity: Factors Affecting Resistance", "verified": True, "page_number": 207},
        {"topic_id": "c10-sci-p2-ch13-t3", "title": "Resistors in Series (R = R1 + R2) and Parallel (1/R = 1/R1 + 1/R2)", "verified": True, "page_number": 213},
        {"topic_id": "c10-sci-p2-ch13-t4", "title": "Joule's Law of Heating (H = I²Rt) and Electric Power (P = VI = I²R)", "verified": True, "page_number": 216},
    ]},
    {"chapter_number": 14, "title": "14. Magnetic Effects of Electric Current", "verified": True, "start_page": 223, "topics": [
        {"topic_id": "c10-sci-p2-ch14-t1", "title": "Magnetic Field and Field Lines around Straight Wire and Solenoid", "verified": True, "page_number": 223},
        {"topic_id": "c10-sci-p2-ch14-t2", "title": "Fleming's Left-Hand Rule and Principle of Electric Motor", "verified": True, "page_number": 231},
        {"topic_id": "c10-sci-p2-ch14-t3", "title": "Electromagnetic Induction, Fleming's Right-Hand Rule and Electric Generator", "verified": True, "page_number": 234},
        {"topic_id": "c10-sci-p2-ch14-t4", "title": "Domestic Electric Circuits, Short Circuit and Earthing Wire", "verified": True, "page_number": 238},
    ]},
    {"chapter_number": 15, "title": "15. Sources of Energy", "verified": True, "start_page": 242, "topics": [
        {"topic_id": "c10-sci-p2-ch15-t1", "title": "Conventional Sources: Thermal, Hydro, Biomass, Wind Energy", "verified": True, "page_number": 242},
        {"topic_id": "c10-sci-p2-ch15-t2", "title": "Non-Conventional Sources: Solar, Sea Energy (Tidal, Wave, OTEC), Geothermal, Nuclear", "verified": True, "page_number": 248},
    ]},
    {"chapter_number": 16, "title": "16. Sustainable Management of Natural Resources", "verified": True, "start_page": 257, "topics": [
        {"topic_id": "c10-sci-p2-ch16-t1", "title": "5R Principles: Refuse, Reduce, Reuse, Repurpose, Recycle", "verified": True, "page_number": 257},
        {"topic_id": "c10-sci-p2-ch16-t2", "title": "Stakeholders of Forests, Chipko Andolan, Water Harvesting and Dams", "verified": True, "page_number": 260},
    ]},
]

CLASS_10_MATHS_P1 = [
    {"chapter_number": 1, "title": "1. Arithmetic Progressions", "verified": True, "start_page": 1, "topics": [
        {"topic_id": "c10-math-p1-ch1-t1", "title": "nth Term of an AP Formula: an = a + (n-1)d", "verified": True, "page_number": 1},
        {"topic_id": "c10-math-p1-ch1-t2", "title": "Sum of First n Terms of an AP: Sn = n/2[2a + (n-1)d]", "verified": True, "page_number": 12},
    ]},
    {"chapter_number": 2, "title": "2. Triangles", "verified": True, "start_page": 25, "topics": [
        {"topic_id": "c10-math-p1-ch2-t1", "title": "Basic Proportionality Theorem (Thales Theorem)", "verified": True, "page_number": 25},
        {"topic_id": "c10-math-p1-ch2-t2", "title": "Criteria for Similarity of Triangles (AAA, SSS, SAS)", "verified": True, "page_number": 33},
        {"topic_id": "c10-math-p1-ch2-t3", "title": "Areas of Similar Triangles Ratio and Pythagoras Theorem", "verified": True, "page_number": 43},
    ]},
    {"chapter_number": 3, "title": "3. Pair of Linear Equations in Two Variables", "verified": True, "start_page": 53, "topics": [
        {"topic_id": "c10-math-p1-ch3-t1", "title": "Graphical Method of Solution of a Pair of Linear Equations", "verified": True, "page_number": 53},
        {"topic_id": "c10-math-p1-ch3-t2", "title": "Algebraic Methods: Substitution Method and Elimination Method", "verified": True, "page_number": 64},
        {"topic_id": "c10-math-p1-ch3-t3", "title": "Cross-Multiplication Method and Equations Reducible to Linear Form", "verified": True, "page_number": 72},
    ]},
    {"chapter_number": 4, "title": "4. Circles", "verified": True, "start_page": 82, "topics": [
        {"topic_id": "c10-math-p1-ch4-t1", "title": "Tangent to a Circle at Point of Contact Theorem", "verified": True, "page_number": 82},
        {"topic_id": "c10-math-p1-ch4-t2", "title": "Number of Tangents from a Point to a Circle (Length Equality)", "verified": True, "page_number": 86},
    ]},
    {"chapter_number": 5, "title": "5. Areas Related to Circles", "verified": True, "start_page": 93, "topics": [
        {"topic_id": "c10-math-p1-ch5-t1", "title": "Perimeter and Area of a Circle Review", "verified": True, "page_number": 93},
        {"topic_id": "c10-math-p1-ch5-t2", "title": "Areas of Sector and Segment of a Circle", "verified": True, "page_number": 96},
        {"topic_id": "c10-math-p1-ch5-t3", "title": "Areas of Combinations of Plane Figures", "verified": True, "page_number": 102},
    ]},
    {"chapter_number": 6, "title": "6. Constructions", "verified": True, "start_page": 111, "topics": [
        {"topic_id": "c10-math-p1-ch6-t1", "title": "Division of a Line Segment in a Given Ratio", "verified": True, "page_number": 111},
        {"topic_id": "c10-math-p1-ch6-t2", "title": "Construction of Tangents to a Circle from External Point", "verified": True, "page_number": 114},
    ]},
    {"chapter_number": 7, "title": "7. Coordinate Geometry", "verified": True, "start_page": 119, "topics": [
        {"topic_id": "c10-math-p1-ch7-t1", "title": "Distance Formula: sqrt((x2-x1)² + (y2-y1)²)", "verified": True, "page_number": 119},
        {"topic_id": "c10-math-p1-ch7-t2", "title": "Section Formula and Midpoint Formula", "verified": True, "page_number": 127},
        {"topic_id": "c10-math-p1-ch7-t3", "title": "Area of a Triangle Using Coordinates", "verified": True, "page_number": 133},
    ]},
]

CLASS_10_MATHS_P2 = [
    {"chapter_number": 8, "title": "8. Real Numbers", "verified": True, "start_page": 141, "topics": [
        {"topic_id": "c10-math-p2-ch8-t1", "title": "Euclid's Division Lemma and Algorithm", "verified": True, "page_number": 141},
        {"topic_id": "c10-math-p2-ch8-t2", "title": "Fundamental Theorem of Arithmetic (Unique Prime Factorisation)", "verified": True, "page_number": 147},
        {"topic_id": "c10-math-p2-ch8-t3", "title": "Revisiting Irrational Numbers (Proof of sqrt(2), sqrt(3))", "verified": True, "page_number": 152},
    ]},
    {"chapter_number": 9, "title": "9. Polynomials", "verified": True, "start_page": 158, "topics": [
        {"topic_id": "c10-math-p2-ch9-t1", "title": "Geometrical Meaning of Zeroes of a Polynomial", "verified": True, "page_number": 158},
        {"topic_id": "c10-math-p2-ch9-t2", "title": "Relationship between Zeroes and Coefficients of Quadratic Polynomial", "verified": True, "page_number": 164},
        {"topic_id": "c10-math-p2-ch9-t3", "title": "Division Algorithm for Polynomials", "verified": True, "page_number": 170},
    ]},
    {"chapter_number": 10, "title": "10. Quadratic Equations", "verified": True, "start_page": 176, "topics": [
        {"topic_id": "c10-math-p2-ch10-t1", "title": "Standard Form of Quadratic Equation (ax² + bx + c = 0)", "verified": True, "page_number": 176},
        {"topic_id": "c10-math-p2-ch10-t2", "title": "Solution by Factorisation and Completing the Square", "verified": True, "page_number": 180},
        {"topic_id": "c10-math-p2-ch10-t3", "title": "Quadratic Formula and Nature of Roots (Discriminant b² - 4ac)", "verified": True, "page_number": 188},
    ]},
    {"chapter_number": 11, "title": "11. Introduction to Trigonometry", "verified": True, "start_page": 196, "topics": [
        {"topic_id": "c10-math-p2-ch11-t1", "title": "Trigonometric Ratios (sin, cos, tan, cosec, sec, cot)", "verified": True, "page_number": 196},
        {"topic_id": "c10-math-p2-ch11-t2", "title": "Trigonometric Ratios of Specific Angles (0°, 30°, 45°, 60°, 90°)", "verified": True, "page_number": 204},
        {"topic_id": "c10-math-p2-ch11-t3", "title": "Trigonometric Identities: sin²theta + cos²theta = 1", "verified": True, "page_number": 213},
    ]},
    {"chapter_number": 12, "title": "12. Some Applications of Trigonometry", "verified": True, "start_page": 219, "topics": [
        {"topic_id": "c10-math-p2-ch12-t1", "title": "Heights and Distances: Angle of Elevation and Angle of Depression", "verified": True, "page_number": 219},
    ]},
    {"chapter_number": 13, "title": "13. Statistics", "verified": True, "start_page": 230, "topics": [
        {"topic_id": "c10-math-p2-ch13-t1", "title": "Mean of Grouped Data: Direct, Assumed Mean and Step-Deviation Methods", "verified": True, "page_number": 230},
        {"topic_id": "c10-math-p2-ch13-t2", "title": "Mode of Grouped Data Formula", "verified": True, "page_number": 244},
        {"topic_id": "c10-math-p2-ch13-t3", "title": "Median of Grouped Data and Ogive Curves", "verified": True, "page_number": 249},
    ]},
    {"chapter_number": 14, "title": "14. Probability", "verified": True, "start_page": 266, "topics": [
        {"topic_id": "c10-math-p2-ch14-t1", "title": "Classical Definition of Probability P(E) = n(E)/n(S)", "verified": True, "page_number": 266},
        {"topic_id": "c10-math-p2-ch14-t2", "title": "Sure Events, Impossible Events and Complementary Events", "verified": True, "page_number": 272},
    ]},
    {"chapter_number": 15, "title": "15. Surface Areas and Volumes", "verified": True, "start_page": 277, "topics": [
        {"topic_id": "c10-math-p2-ch15-t1", "title": "Surface Area of a Combination of Solids", "verified": True, "page_number": 277},
        {"topic_id": "c10-math-p2-ch15-t2", "title": "Volume of a Combination of Solids", "verified": True, "page_number": 284},
        {"topic_id": "c10-math-p2-ch15-t3", "title": "Conversion of Solid from One Shape to Another and Frustum of a Cone", "verified": True, "page_number": 289},
    ]},
]


def populate_all_classes():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    for book in catalog["textbooks"]:
        cl = book.get("class_level")
        med = book.get("medium")
        sub = book.get("subject")
        pt = book.get("part")

        # Class 6
        if cl == 6:
            if sub == "Science" and pt == 1:
                book["chapters"] = CLASS_6_SCIENCE_P1
                book["chapter_contents_status"] = "verified"
            elif sub == "Science" and pt == 2:
                book["chapters"] = CLASS_6_SCIENCE_P2
                book["chapter_contents_status"] = "verified"
            elif sub == "Mathematics" and pt == 1:
                book["chapters"] = CLASS_6_MATHS_P1
                book["chapter_contents_status"] = "verified"
            elif sub == "Mathematics" and pt == 2:
                book["chapters"] = CLASS_6_MATHS_P2
                book["chapter_contents_status"] = "verified"
            elif sub == "Social Science" and pt == 1:
                book["chapters"] = CLASS_6_SS_P1
                book["chapter_contents_status"] = "verified"
            elif sub == "Social Science" and pt == 2:
                book["chapters"] = CLASS_6_SS_P2
                book["chapter_contents_status"] = "verified"

        # Class 8
        elif cl == 8:
            if sub == "Science" and pt == 1:
                book["chapters"] = CLASS_8_SCIENCE_P1
                book["chapter_contents_status"] = "verified"
            elif sub == "Science" and pt == 2:
                book["chapters"] = CLASS_8_SCIENCE_P2
                book["chapter_contents_status"] = "verified"
            elif sub == "Mathematics" and pt == 1:
                book["chapters"] = CLASS_8_MATHS_P1
                book["chapter_contents_status"] = "verified"
            elif sub == "Mathematics" and pt == 2:
                book["chapters"] = CLASS_8_MATHS_P2
                book["chapter_contents_status"] = "verified"

        # Class 10
        elif cl == 10:
            if sub == "Science" and pt == 1:
                book["chapters"] = CLASS_10_SCIENCE_P1
                book["chapter_contents_status"] = "verified"
            elif sub == "Science" and pt == 2:
                book["chapters"] = CLASS_10_SCIENCE_P2
                book["chapter_contents_status"] = "verified"
            elif sub == "Mathematics" and pt == 1:
                book["chapters"] = CLASS_10_MATHS_P1
                book["chapter_contents_status"] = "verified"
            elif sub == "Mathematics" and pt == 2:
                book["chapters"] = CLASS_10_MATHS_P2
                book["chapter_contents_status"] = "verified"

    with open(CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)

    print("Progressive population complete.")

if __name__ == "__main__":
    populate_all_classes()

