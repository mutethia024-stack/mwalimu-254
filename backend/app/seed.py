from .models import Lesson, engine, create_db_and_tables
from sqlmodel import Session, select
from .vector_store import get_store


def seed_sample_data():
    create_db_and_tables()
    
    # Comprehensive Kenya curriculum lessons
    sample = [
        # Primary 1 - English
        Lesson(grade="Primary 1", subject="English", title="Alphabet - Letters A to Z", language="English", content="The alphabet consists of 26 letters. Letters are the building blocks of words. We learn to recognize uppercase and lowercase letters. Example: A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z."),
        
        # Primary 1 - Mathematics
        Lesson(grade="Primary 1", subject="Mathematics", title="Numbers 1 to 10", language="English", content="Numbers from 1 to 10 are the foundation of mathematics. We learn to count, write, and recognize these numbers. Addition and subtraction begin with these numbers. Example: 1 one, 2 two, 3 three, 4 four, 5 five, 6 six, 7 seven, 8 eight, 9 nine, 10 ten."),
        
        # Primary 1 - Environmental Science
        Lesson(grade="Primary 1", subject="Environmental Science", title="Parts of the Body", language="English", content="Our body has different parts including head, eyes, ears, nose, mouth, arms, hands, legs, and feet. Each part has a specific function. We use our eyes to see, ears to hear, nose to smell, mouth to speak and eat."),
        
        # Primary 2 - English
        Lesson(grade="Primary 2", subject="English", title="Simple Sentences", language="English", content="A sentence is a group of words that makes complete sense. A simple sentence has a subject and a verb. Example: The cat sleeps. The boy runs. She reads a book."),
        
        # Primary 2 - Mathematics
        Lesson(grade="Primary 2", subject="Mathematics", title="Addition up to 99", language="English", content="Addition means putting numbers together to find the total. We add using columns: units and tens. Example: 25 + 14 = 39. The plus sign (+) means add. The equals sign (=) shows the answer."),
        
        # Primary 2 - Science
        Lesson(grade="Primary 2", subject="Science", title="Plants and Their Parts", language="English", content="Plants, stem, leaves, flowers have roots, and fruits. Roots absorb water from soil. Stem carries water to leaves. Leaves make food for the plant. Flowers become fruits with seeds."),
        
        # Primary 3 - English
        Lesson(grade="Primary 3", subject="English", title="Nouns - Common and Proper", language="English", content="A noun is a name of a person, place, thing, or idea. Common nouns name general things: dog, city, school. Proper nouns name specific things and start with capital letters: Kenya, Mary, Nairobi."),
        
        # Primary 3 - Mathematics
        Lesson(grade="Primary 3", subject="Mathematics", title="Multiplication Basics", language="English", content="Multiplication is repeated addition. The sign (×) means multiply. Example: 3 × 4 means 3 + 3 + 3 + 3 = 12. Multiplication tables help us memorize basic facts from 1 to 10."),
        
        # Primary 3 - Science
        Lesson(grade="Primary 3", subject="Science", title="The Solar System", language="English", content="The solar system has the Sun at the center with eight planets orbiting around it. The planets are Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune. Earth is where we live."),
        
        # Primary 4 - English
        Lesson(grade="Primary 4", subject="English", title="Verbs - Action Words", language="English", content="A verb is a word that shows action or state of being. Examples: run, eat, sleep, think, is, are. Verbs change form based on tense: present (run), past (ran), future (will run)."),
        
        # Primary 4 - Mathematics
        Lesson(grade="Primary 4", subject="Mathematics", title="Fractions - Parts of a Whole", language="English", content="A fraction shows equal parts of a whole. The top number is the numerator (how many parts we have). The bottom number is the denominator (total equal parts). Example: 3/4 means 3 parts out of 4 equal parts."),
        
        # Primary 4 - Science
        Lesson(grade="Primary 4", subject="Science", title="States of Matter", language="English", content="Matter exists in three states: solid, liquid, and gas. Solids have fixed shape and volume (ice, rock). Liquids take the shape of their container (water, milk). Gases fill the available space (air, steam)."),
        
        # Primary 4 - Social Studies
        Lesson(grade="Primary 4", subject="Social Studies", title="Kenya's Provinces", language="English", content="Kenya was divided into 8 provinces: Nairobi, Central, Coast, Eastern, North Eastern, Rift Valley, Western, and Nyanza. Each province has unique features, cultures, and economic activities."),
        
        # Primary 5 - English
        Lesson(grade="Primary 5", subject="English", title="Pronouns - Personal and Possessive", language="English", content="Pronouns replace nouns. Personal pronouns: I, you, he, she, it, we, they. Possessive pronouns show ownership: my, your, his, her, its, our, their. Example: This is my book. It is hers."),
        
        # Primary 5 - Mathematics
        Lesson(grade="Primary 5", subject="Mathematics", title="Decimals", language="English", content="Decimals represent parts of a whole using tenths, hundredths, and thousandths. The decimal point separates whole numbers from fractional parts. Example: 3.5 means 3 and 5 tenths."),
        
        # Primary 5 - Science
        Lesson(grade="Primary 5", subject="Science", title="Photosynthesis", language="English", content="Photosynthesis is how plants make food. Plants use sunlight, water, and carbon dioxide to make glucose (food) and oxygen. Leaves contain chlorophyll which captures sunlight. Equation: Carbon dioxide + Water + Light = Glucose + Oxygen."),
        
        # Primary 5 - Christian Religious Education
        Lesson(grade="Primary 5", subject="Christian Religious Education", title="The Creation Story", language="English", content="God created the world in six days. On Day 1, light was created. Day 2, sky and water. Day 3, land and plants. Day 4, sun, moon, stars. Day 5, fish and birds. Day 6, animals and humans. Day 7, God rested."),
        
        # Primary 6 - Mathematics
        Lesson(grade="Primary 6", subject="Mathematics", title="Fractions - Operations", language="English", content="We can add, subtract, multiply, and divide fractions. To add fractions with same denominator: add numerators, keep denominator. Example: 1/4 + 2/4 = 3/4. For different denominators, find common denominator first."),
        
        # Primary 6 - Mathematics
        Lesson(grade="Primary 6", subject="Mathematics", title="Percentages", language="English", content="Percent means per hundred. The symbol % means percent. To convert fraction to percent: multiply by 100. Example: 3/4 = 0.75 = 75%. To find percentage of a number: 50% of 80 = 50/100 × 80 = 40."),
        
        # Primary 6 - Science
        Lesson(grade="Primary 6", subject="Science", title="The Human Digestive System", language="English", content="The digestive system breaks down food for the body. Parts: mouth (chewing), esophagus (tube to stomach), stomach (mixes with acids), small intestine (absorbs nutrients), large intestine (removes waste)."),
        
        # Primary 6 - Science
        Lesson(grade="Primary 6", subject="Science", title="Electricity and Circuits", language="English", content="Electricity flows in a circuit. A simple circuit needs: power source (battery), wires, and load (bulb). Conductors allow electricity to flow (metals). Insulators stop flow (plastic, rubber)."),
        
        # Primary 6 - Kiswahili
        Lesson(grade="Primary 6", subject="Kiswahili", title="Kiswahili - Msamiati wa Kawaida", language="Kiswahili", content="Msamiati ni maneno yanayowakilisha vitu. Mifano: nyumba (house), gari (car), mti (tree), kitabu (book), simu (phone). Kiswahili ni lugha ya taifa Kenya."),
        
        # Primary 6 - Kiswahili
        Lesson(grade="Primary 6", subject="Kiswahili", title="Kusoma na Kuandika", language="Kiswahili", content="Kusoma ni kuchukua maarifa kutoka maneno. Kuandika ni kutoa mawazo yetu kwa kutumia herufi. Tunapaswa kusoma na kuandika kila siku ili kuboresha lugha yetu."),
        
        # Primary 7 - Mathematics
        Lesson(grade="Primary 7", subject="Mathematics", title="Algebra - Introduction to Variables", language="English", content="Algebra uses letters to represent numbers. These letters are called variables. Example: x + 5 = 10, solve for x. x = 10 - 5 = 5. Variables can represent unknown values we need to find."),
        
        # Primary 7 - Science
        Lesson(grade="Primary 7", subject="Science", title="Classification of Living Things", language="English", content="Living things are classified into kingdoms: Plants (make their own food), Animals (eat other organisms), Fungi (decompose organic matter), Bacteria (microscopic organisms). Each kingdom has unique characteristics."),
        
        # Primary 7 - Science
        Lesson(grade="Primary 7", subject="Science", title="Force and Motion", language="English", content="Force causes objects to move, stop, or change direction. Types: gravity (pulls objects down), friction (slows moving objects), magnetic force (attracts metals). Speed measures how fast something moves."),
        
        # Primary 7 - Social Studies
        Lesson(grade="Primary 7", subject="Social Studies", title="Kenya's History - Independence", language="English", content="Kenya became independent on December 12, 1963. Jomo Kenyatta was the first President. The independence movement was led by Kenya African Union (KAU). The flag colors represent unity and peace."),
        
        # Primary 8 - Mathematics
        Lesson(grade="Primary 8", subject="Mathematics", title="Geometry - Angles and Triangles", language="English", content="Angles are measured in degrees. Types: acute (less than 90°), right (90°), obtuse (more than 180°). Triangles: equilateral (3 equal sides), isosceles (2 equal sides), scalene (no equal sides). Sum of angles in triangle = 180°."),
        
        # Primary 8 - Science
        Lesson(grade="Primary 8", subject="Science", title="Reproduction in Plants and Animals", language="English", content="Reproduction creates new living things. Plants reproduce through seeds (sexual) and stems/roots (asexual). Animals reproduce sexually. Humans have male and female reproductive systems."),
        
        # Primary 8 - Science
        Lesson(grade="Primary 8", subject="Science", title="Water Cycle", language="English", content="The water cycle shows how water moves. Steps: evaporation (water to vapor), condensation (vapor to clouds), precipitation (rain, snow). The cycle repeats continuously, providing fresh water on Earth."),
        
        # Form 1 - Biology
        Lesson(grade="Form 1", subject="Biology", title="Introduction to Biology", language="English", content="Biology is the study of living things. Characteristics of life: movement, respiration, sensitivity, growth, reproduction, excretion, nutrition. Living things are organized from cells to systems."),
        
        # Form 1 - Biology
        Lesson(grade="Form 1", subject="Biology", title="Cell Structure and Function", language="English", content="Cells are the basic units of life. Parts: nucleus (controls cell activities), cytoplasm (where reactions happen), cell membrane (controls what enters/exits), mitochondria (produces energy), vacuole (stores materials)."),
        
        # Form 1 - Chemistry
        Lesson(grade="Form 1", subject="Chemistry", title="Matter - Composition", language="English", content="Matter is anything that has mass and takes up space. It exists as solids, liquids, or gases. Elements are pure substances made of one type of atom. Compounds are substances formed when elements combine chemically."),
        
        # Form 1 - Physics
        Lesson(grade="Form 1", subject="Physics", title="Measurement", language="English", content="Physics studies matter, energy, and their interactions. Measurement uses SI units: meter (length), kilogram (mass), second (time). Accuracy is how close a measurement is to true value. Precision is consistency of measurements."),
        
        # Form 1 - Mathematics
        Lesson(grade="Form 1", subject="Mathematics", title="Algebraic Expressions", language="English", content="An algebraic expression contains numbers and variables connected by operations. Example: 3x + 2y - 5. Like terms have same variables raised to same power: 3x and 5x are like terms. We can simplify by combining like terms."),
        
        # Form 2 - Biology
        Lesson(grade="Form 2", subject="Biology", title="Cell Division - Mitosis and Meiosis", language="English", content="Cell division creates new cells. Mitosis creates identical cells for growth and repair (1 cell → 2 cells). Meiosis creates sex cells with half the chromosomes (1 cell → 4 cells). This ensures offspring have correct chromosome number."),
        
        # Form 2 - Biology
        Lesson(grade="Form 2", subject="Biology", title="Nutrition in Humans", language="English", content="Humans need nutrients: carbohydrates (energy), proteins (growth and repair), fats (energy storage), vitamins and minerals (body functions), water (transport and cooling), fiber (digestion health)."),
        
        # Form 2 - Chemistry
        Lesson(grade="Form 2", subject="Chemistry", title="Chemical Reactions", language="English", content="Chemical reactions create new substances. Signs: color change, gas production, temperature change, precipitate forms. Types: combination (A + B → AB), decomposition (AB → A + B), combustion (burning with oxygen)."),
        
        # Form 2 - Physics
        Lesson(grade="Form 2", subject="Physics", title="Force and Newton's Laws", language="English", content="Newton's First Law: objects stay at rest or in motion unless acted upon. Second Law: F = ma (force equals mass times acceleration). Third Law: for every action, there is an equal and opposite reaction."),
        
        # Form 2 - Mathematics
        Lesson(grade="Form 2", subject="Mathematics", title="Linear Equations", language="English", content="A linear equation has variables to power 1 only. Example: 2x + 3 = 11. To solve: isolate the variable. 2x = 11 - 3 = 8, then x = 8/2 = 4. Graph of linear equation is a straight line."),
        
        # Form 3 - Biology
        Lesson(grade="Form 3", subject="Biology", title="Respiration", language="English", content="Respiration releases energy from food. Aerobic respiration needs oxygen: glucose + oxygen → carbon dioxide + water + energy. Anaerobic respiration occurs without oxygen, producing lactic acid or alcohol."),
        
        # Form 3 - Biology
        Lesson(grade="Form 3", subject="Biology", title="Excretion in Humans", language="English", content="Excretion removes waste products. Organs: kidneys (filter blood, make urine), lungs (remove carbon dioxide), skin (removes sweat with salts), liver (removes toxins, makes bile)."),
        
        # Form 3 - Chemistry
        Lesson(grade="Form 3", subject="Chemistry", title="Acids, Bases, and Salts", language="English", content="Acids have pH less than 7, taste sour, turn litmus red. Bases have pH greater than 7, taste bitter, feel slippery, turn litmus blue. Neutral substances have pH 7. Salts form when acid reacts with base."),
        
        # Form 3 - Physics
        Lesson(grade="Form 3", subject="Physics", title="Work, Energy, and Power", language="English", content="Work = force × distance (joules). Energy is the ability to do work. Forms: kinetic (motion), potential (position), heat, light, electrical. Power = work/time (watts)."),
        
        # Form 3 - Mathematics
        Lesson(grade="Form 3", subject="Mathematics", title="Quadratic Equations", language="English", content="A quadratic equation has form ax² + bx + c = 0. Solutions found using: factoring, completing the square, or quadratic formula: x = (-b ± √(b²-4ac)) / 2a. The graph is a parabola."),
        
        # Form 3 - Mathematics
        Lesson(grade="Form 3", subject="Mathematics", title="Trigonometry Basics", language="English", content="Trigonometry studies triangle relationships. In right triangles: sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent. These ratios help find unknown sides and angles."),
        
        # Form 4 - Biology
        Lesson(grade="Form 4", subject="Biology", title="Reproduction", language="English", content="Reproduction ensures species survival. Asexual: budding, fission, spore formation (one parent). Sexual: fusion of male and female gametes (two parents). In humans, male gamete is sperm, female is ovum."),
        
        # Form 4 - Biology
        Lesson(grade="Form 4", subject="Biology", title="Genetics and Inheritance", language="English", content="Genetics studies how traits pass from parents to offspring. Genes are units of inheritance on chromosomes. Dominant genes show their trait. Recessive genes only show when paired with another recessive gene."),
        
        # Form 4 - Chemistry
        Lesson(grade="Form 4", subject="Chemistry", title="Organic Chemistry", language="English", content="Organic chemistry studies carbon compounds. Hydrocarbons contain only carbon and hydrogen. Alkanes are saturated (single bonds): methane CH₄, ethane C₂H₆. Alkenes are unsaturated (double bonds): ethene C₂H₄."),
        
        # Form 4 - Physics
        Lesson(grade="Form 4", subject="Physics", title="Electromagnetism", language="English", content="Electricity and magnetism are related. Current-carrying wires create magnetic fields. Motors convert electrical energy to motion. Generators convert motion to electrical energy. Transformers change voltage."),
    ]

    with Session(engine) as session:
        result = session.exec(select(Lesson))
        lessons = result.all()

        # Clear existing lessons and reseed with new data
        for l in lessons:
            session.delete(l)
        session.commit()
        
        # Add all new sample data
        for l in sample:
            session.add(l)
        session.commit()
        
        # Re-fetch after commit to get persisted IDs
        lessons = session.exec(select(Lesson)).all()
        print(f"Seeded {len(lessons)} lessons successfully!")

        # Build vector index from lessons
        docs = [{"id": l.id, "grade": l.grade, "subject": l.subject, "title": l.title, "content": l.content} for l in lessons]
        store = get_store()
        store.build_index(docs)
        print(f"Built vector index with {len(docs)} documents!")


if __name__ == "__main__":
    seed_sample_data()
    print("Seeded comprehensive curriculum data into ai_tutor.db and built vector index")
