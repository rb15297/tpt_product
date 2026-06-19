"""
Content data for the 5th Grade NGSS Science Escape Room.
All questions, answers, codes, and room descriptions.
"""

PRODUCT_TITLE = "Science Escape Room: 5th Grade NGSS Test Prep Review"
PRODUCT_SUBTITLE = "The Science Lab Lockdown"
TAGLINE = "A rogue AI has locked down the school science lab!\nUse your science knowledge to solve challenges and escape!"

# Master unlock: all four room codes in order (hyphen-separated for readability)
MASTER_CODE = "4729-538-6105-362"

# Color scheme
COLORS = {
    "primary_dark": "1B3A4B",    # Dark teal
    "primary": "2E86AB",          # Teal blue
    "primary_light": "A3D5FF",    # Light blue
    "accent": "F18F01",           # Orange
    "accent2": "C73E1D",          # Red-orange
    "success": "3BB273",          # Green
    "bg_light": "F5F5F5",         # Light gray
    "bg_white": "FFFFFF",
    "text_dark": "1A1A2E",        # Near black
    "text_medium": "4A4A4A",      # Medium gray
    "room1": "6C63FF",            # Purple (Matter)
    "room2": "2ECC71",            # Green (Life)
    "room3": "E67E22",            # Orange (Earth)
    "room4": "2980B9",            # Blue (Space)
}

ROOMS = [
    {
        "number": 1,
        "name": "Matter Station",
        "icon": "🧪",
        "color": "room1",
        "standard_label": "5-PS1 Matter & Its Interactions",
        "intro": (
            "Welcome to the MATTER STATION!\n\n"
            "The rogue AI has scrambled all the chemistry experiments. "
            "Substances are mixed up, measurements are wrong, and models "
            "are incomplete.\n\n"
            "Complete all challenges in the room, then check in once with your teacher "
            "(they give you one digit per answer you chose — see slides). "
            "Use those digits on the room code slide to test if you've solved the room."
        ),
        "challenges": [
            {
                "id": "1A",
                "standard": "5-PS1-1",
                "practice": "Developing and Using Models",
                "crosscut": "Scale, Proportion, and Quantity",
                "question": (
                    "A scientist zooms in on a drop of water using a super-powerful "
                    "microscope. She sees tiny particles moving around.\n\n"
                    "Which model BEST explains what she observes?"
                ),
                "choices": [
                    "A) Water is made of tiny particles that are always in motion",
                    "B) Water is a smooth, continuous liquid with no gaps",
                    "C) The particles she sees are dust floating in the water",
                    "D) Water only has particles when it is heated",
                ],
                "answer": "A",
                "answer_idx": 0,
                "digits": {"A": "4", "B": "1", "C": "8", "D": "6"},
                "explanation": (
                    "Matter is made of particles too small to be seen. These particles "
                    "are always moving, even in liquids. (5-PS1-1)"
                ),
            },
            {
                "id": "1B",
                "standard": "5-PS1-2",
                "practice": "Analyzing and Interpreting Data",
                "crosscut": "Cause and Effect",
                "question": (
                    "Marcus measured 50 grams of baking soda and 100 mL of vinegar "
                    "(which weighs 100 grams). He mixed them in a sealed container. "
                    "The mixture fizzed and produced a gas.\n\n"
                    "What is the TOTAL weight of everything in the sealed container "
                    "after the reaction?"
                ),
                "choices": [
                    "A) Less than 150 grams because gas was produced",
                    "B) Exactly 150 grams because matter is conserved",
                    "C) More than 150 grams because a new substance formed",
                    "D) It is impossible to predict without more information",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "2", "B": "7", "C": "0", "D": "5"},
                "explanation": (
                    "The total weight stays the same (150g) because matter is "
                    "conserved — it cannot be created or destroyed. The gas is "
                    "still inside the sealed container. (5-PS1-2)"
                ),
            },
            {
                "id": "1C",
                "standard": "5-PS1-3",
                "practice": "Constructing Explanations",
                "crosscut": "Patterns",
                "question": (
                    "A student has 4 unknown substances. She tests their properties:\n\n"
                    "  Substance W: dissolves in water, white powder\n"
                    "  Substance X: does not dissolve, silver solid, magnetic\n"
                    "  Substance Y: dissolves in water, white crystals\n"
                    "  Substance Z: does not dissolve, brown powder, not magnetic\n\n"
                    "The teacher says one substance is iron. Which one is it?"
                ),
                "choices": [
                    "A) Substance W",
                    "B) Substance X",
                    "C) Substance Y",
                    "D) Substance Z",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "9", "B": "2", "C": "4", "D": "3"},
                "explanation": (
                    "Iron is a silver-colored metal that is magnetic and does not "
                    "dissolve in water. Substance X matches all these properties. "
                    "Scientists identify materials by testing their properties. (5-PS1-3)"
                ),
            },
            {
                "id": "1D",
                "standard": "5-PS1-4",
                "practice": "Engaging in Argument from Evidence",
                "crosscut": "Cause and Effect",
                "question": (
                    "Aisha mixes two clear liquids together. The mixture turns bright "
                    "yellow and feels warm.\n\n"
                    "Which statement BEST explains what happened?"
                ),
                "choices": [
                    "A) The liquids just changed color but stayed the same substances",
                    "B) A new substance formed because the color and temperature changed",
                    "C) The liquids evaporated and left behind a yellow substance",
                    "D) The warm feeling means the liquids were already warm before mixing",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "1", "B": "9", "C": "5", "D": "7"},
                "explanation": (
                    "A color change and temperature change are evidence that a chemical "
                    "reaction occurred and new substances formed. (5-PS1-4)"
                ),
            },
        ],
        "code": "4729",
    },
    {
        "number": 2,
        "name": "Life Lab",
        "icon": "🌿",
        "color": "room2",
        "standard_label": "5-LS Ecosystems & Life Science",
        "intro": (
            "Welcome to the LIFE LAB!\n\n"
            "The AI has disrupted all the ecosystem models and plant "
            "experiments. Food webs are tangled, and growth data is "
            "scrambled.\n\n"
            "Complete all challenges in the room, then check in once with your teacher "
            "(one digit per answer you chose — see slides). "
            "Test your digit string on the room code slide before moving on."
        ),
        "challenges": [
            {
                "id": "2A",
                "standard": "5-LS1-1",
                "practice": "Engaging in Argument from Evidence",
                "crosscut": "Energy and Matter",
                "question": (
                    "Two identical plants are set up for an experiment:\n\n"
                    "  Plant A: Gets sunlight, water, and air\n"
                    "  Plant B: Gets sunlight and water, but is sealed in a "
                    "container with NO air\n\n"
                    "After 4 weeks, Plant A grew 12 cm but Plant B barely grew at all.\n\n"
                    "What does this experiment BEST support?"
                ),
                "choices": [
                    "A) Plants get most of their food from the soil",
                    "B) Plants need air (carbon dioxide) to grow and make food",
                    "C) Plants cannot grow without soil nutrients",
                    "D) Sunlight is not important for plant growth",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "3", "B": "5", "C": "1", "D": "7"},
                "explanation": (
                    "Plants get the materials they need for growth chiefly from "
                    "air (carbon dioxide) and water, NOT from soil. This experiment "
                    "shows that without air, the plant couldn't grow. (5-LS1-1)"
                ),
            },
            {
                "id": "2B",
                "standard": "5-LS2-1",
                "practice": "Developing and Using Models",
                "crosscut": "Systems and System Models",
                "question": (
                    "Study this food web:\n\n"
                    "  Sun → Grass → Grasshopper → Frog → Snake → Hawk\n"
                    "                 Grass → Rabbit → Snake\n"
                    "  (Mushrooms decompose dead organisms back into nutrients)\n\n"
                    "If a disease killed most of the frogs, what would MOST LIKELY "
                    "happen first?"
                ),
                "choices": [
                    "A) Grasshopper population would increase",
                    "B) Hawk population would increase",
                    "C) Grass would stop growing",
                    "D) Mushrooms would disappear",
                ],
                "answer": "A",
                "answer_idx": 0,
                "digits": {"A": "3", "B": "6", "C": "2", "D": "0"},
                "explanation": (
                    "With fewer frogs eating grasshoppers, the grasshopper "
                    "population would increase. In a food web, removing a predator "
                    "allows its prey to increase. (5-LS2-1)"
                ),
            },
            {
                "id": "2C",
                "standard": "5-LS2-1",
                "practice": "Analyzing and Interpreting Data",
                "crosscut": "Energy and Matter",
                "question": (
                    "A scientist tracks matter moving through an ecosystem:\n\n"
                    "  Step 1: Plants absorb CO₂ from air and water from soil\n"
                    "  Step 2: Plants use these to grow leaves, stems, and roots\n"
                    "  Step 3: A deer eats the plants\n"
                    "  Step 4: The deer eventually dies\n"
                    "  Step 5: ???\n\n"
                    "What happens at Step 5 to continue the cycle of matter?"
                ),
                "choices": [
                    "A) The matter in the deer disappears forever",
                    "B) Decomposers break down the deer, returning nutrients to the soil and CO₂ to the air",
                    "C) New matter is created to replace what the deer used",
                    "D) The matter stays in the deer's body permanently",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "4", "B": "8", "C": "1", "D": "5"},
                "explanation": (
                    "Decomposers (bacteria, fungi) break down dead organisms and "
                    "return matter to the environment as nutrients and gases. "
                    "Matter cycles continuously through ecosystems. (5-LS2-1)"
                ),
            },
        ],
        "code": "538",
    },
    {
        "number": 3,
        "name": "Earth Observatory",
        "icon": "🌍",
        "color": "room3",
        "standard_label": "5-ESS Earth's Systems",
        "intro": (
            "Welcome to the EARTH OBSERVATORY!\n\n"
            "The AI has mixed up all the Earth science data — water "
            "distribution charts are wrong, and the models of Earth's "
            "spheres are disconnected.\n\n"
            "Complete all challenges in the room, then check in once with your teacher "
            "(one digit per answer you chose — see slides). "
            "Test your digit string on the room code slide before moving on."
        ),
        "challenges": [
            {
                "id": "3A",
                "standard": "5-ESS2-1",
                "practice": "Developing and Using Models",
                "crosscut": "Systems and System Models",
                "question": (
                    "A volcano erupts, sending ash and gases into the atmosphere. "
                    "The ash falls on a forest and into a nearby lake.\n\n"
                    "Which Earth systems are interacting in this event?"
                ),
                "choices": [
                    "A) Only the geosphere (land)",
                    "B) Geosphere, atmosphere, biosphere, and hydrosphere",
                    "C) Only the atmosphere and geosphere",
                    "D) Only the hydrosphere (water) and biosphere (living things)",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "2", "B": "6", "C": "4", "D": "8"},
                "explanation": (
                    "The volcano (geosphere) releases material into the air "
                    "(atmosphere), which affects the forest (biosphere) and lake "
                    "(hydrosphere). Earth's systems constantly interact. (5-ESS2-1)"
                ),
            },
            {
                "id": "3B",
                "standard": "5-ESS2-2",
                "practice": "Analyzing and Interpreting Data",
                "crosscut": "Scale, Proportion, and Quantity",
                "question": (
                    "Look at this data about Earth's water:\n\n"
                    "  Oceans (salt water):     97.2%\n"
                    "  Ice caps & glaciers:      2.1%\n"
                    "  Groundwater:              0.6%\n"
                    "  Lakes, rivers, streams:   0.1%\n\n"
                    "Based on this data, which conclusion is BEST supported?"
                ),
                "choices": [
                    "A) Most of Earth's fresh water is easily available in lakes and rivers",
                    "B) Most of Earth's water is salt water, and most fresh water is frozen in ice",
                    "C) There is more fresh water than salt water on Earth",
                    "D) Groundwater is not an important source of fresh water",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "7", "B": "1", "C": "3", "D": "5"},
                "explanation": (
                    "97.2% of Earth's water is salt water in oceans. Of the remaining "
                    "fresh water, most (2.1%) is frozen in ice caps. Only 0.7% is "
                    "liquid fresh water. (5-ESS2-2)"
                ),
            },
            {
                "id": "3C",
                "standard": "5-ESS3-1",
                "practice": "Constructing Explanations",
                "crosscut": "Cause and Effect",
                "question": (
                    "A town wants to reduce its impact on Earth's water resources. "
                    "They are considering these actions:\n\n"
                    "  Action 1: Build a water recycling plant\n"
                    "  Action 2: Plant more trees near the river\n"
                    "  Action 3: Pave more parking lots near the lake\n"
                    "  Action 4: Educate residents about shorter showers\n\n"
                    "Which actions would HELP protect water resources?"
                ),
                "choices": [
                    "A) Actions 1, 2, and 4 only",
                    "B) Actions 1 and 3 only",
                    "C) All four actions",
                    "D) Actions 2 and 3 only",
                ],
                "answer": "A",
                "answer_idx": 0,
                "digits": {"A": "0", "B": "4", "C": "6", "D": "2"},
                "explanation": (
                    "Recycling water (1), planting trees to prevent runoff (2), and "
                    "conserving water (4) all protect water resources. Paving parking "
                    "lots (3) INCREASES runoff and pollution. (5-ESS3-1)"
                ),
            },
            {
                "id": "3D",
                "standard": "5-ESS2-1",
                "practice": "Developing and Using Models",
                "crosscut": "Systems and System Models",
                "question": (
                    "During a heavy rainstorm:\n"
                    "  • Rain falls from clouds (atmosphere)\n"
                    "  • Water flows over rocks and soil (geosphere)\n"
                    "  • The water carries soil into a stream (hydrosphere)\n"
                    "  • Fish in the stream are affected by the muddy water (biosphere)\n\n"
                    "This is an example of:"
                ),
                "choices": [
                    "A) Only the water cycle at work",
                    "B) The four spheres of Earth interacting as a system",
                    "C) Weather that only affects the atmosphere",
                    "D) A process that has no effect on living things",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "3", "B": "5", "C": "7", "D": "9"},
                "explanation": (
                    "This event shows all four Earth spheres (atmosphere, geosphere, "
                    "hydrosphere, biosphere) interacting. Events in one sphere always "
                    "affect the others. (5-ESS2-1)"
                ),
            },
        ],
        "code": "6105",
    },
    {
        "number": 4,
        "name": "Space Command",
        "icon": "🚀",
        "color": "room4",
        "standard_label": "5-ESS1 Space Systems",
        "intro": (
            "Welcome to SPACE COMMAND!\n\n"
            "The AI has scrambled the star charts and observatory data. "
            "Shadow measurements don't make sense, and the star "
            "brightness readings are all wrong.\n\n"
            "Complete every challenge here, check in once with your teacher "
            "(one digit per answer you chose), then test your digits on the room code slide "
            "before unlocking the master override!"
        ),
        "challenges": [
            {
                "id": "4A",
                "standard": "5-ESS1-1",
                "practice": "Engaging in Argument from Evidence",
                "crosscut": "Scale, Proportion, and Quantity",
                "question": (
                    "The Sun and the star Sirius are both stars. The Sun looks "
                    "MUCH brighter in our sky than Sirius, even though Sirius "
                    "actually produces MORE light than the Sun.\n\n"
                    "What is the BEST explanation for why the Sun appears brighter?"
                ),
                "choices": [
                    "A) The Sun is a bigger star than Sirius",
                    "B) The Sun is much closer to Earth than Sirius is",
                    "C) Sirius is not really a star",
                    "D) The Sun produces more energy than any other star",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "1", "B": "3", "C": "8", "D": "4"},
                "explanation": (
                    "The apparent brightness of stars depends on their distance from "
                    "Earth. The Sun appears brightest because it is our closest star "
                    "(about 93 million miles away). Sirius is about 8.6 light-years "
                    "away! (5-ESS1-1)"
                ),
            },
            {
                "id": "4B",
                "standard": "5-ESS1-2",
                "practice": "Analyzing and Interpreting Data",
                "crosscut": "Patterns",
                "question": (
                    "Students measured the length of a flagpole's shadow at "
                    "different times on the same day:\n\n"
                    "  8:00 AM  — Shadow: 15 feet (pointing West)\n"
                    "  12:00 PM — Shadow:  3 feet (pointing North)\n"
                    "  4:00 PM  — Shadow: 12 feet (pointing East)\n\n"
                    "What pattern do these observations show?"
                ),
                "choices": [
                    "A) Shadows are longest at noon when the Sun is highest",
                    "B) Shadows change length and direction as the Sun appears to move across the sky",
                    "C) The flagpole is getting shorter during the day",
                    "D) Shadows always point the same direction",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "2", "B": "6", "C": "0", "D": "5"},
                "explanation": (
                    "As Earth rotates, the Sun appears to move across the sky. "
                    "This causes shadows to change both length (shortest at noon) "
                    "and direction throughout the day. (5-ESS1-2)"
                ),
            },
            {
                "id": "4C",
                "standard": "5-ESS1-2",
                "practice": "Analyzing and Interpreting Data",
                "crosscut": "Patterns",
                "question": (
                    "Mia notices that the constellation Orion is visible in the "
                    "winter night sky but NOT visible in the summer night sky.\n\n"
                    "Why does this pattern happen?"
                ),
                "choices": [
                    "A) Orion moves to a different part of the universe in summer",
                    "B) As Earth orbits the Sun, different parts of space are visible at night during different seasons",
                    "C) Stars turn off and on during different seasons",
                    "D) Summer clouds always block the view of Orion",
                ],
                "answer": "B",
                "answer_idx": 1,
                "digits": {"A": "7", "B": "2", "C": "4", "D": "9"},
                "explanation": (
                    "As Earth orbits the Sun throughout the year, we face different "
                    "directions in space at night. This is why different constellations "
                    "are visible in different seasons. (5-ESS1-2)"
                ),
            },
        ],
        "code": "362",
    },
]


TEACHER_NOTES = {
    "setup_time": "10-15 minutes",
    "activity_time": "45-60 minutes",
    "grouping": "Groups of 2-4 students recommended",
    "materials_digital": [
        "Chromebook, laptop, or tablet (one per group)",
        "Student recording sheet (one per student or group)",
    ],
    "materials_print": [
        "Printed room challenge pages (one set per group)",
        "Student recording sheet (one per student or group)",
        "Scissors (optional, for cutting lock code cards)",
        "Envelopes or folders (optional, for organizing rooms)",
    ],
    "differentiation": {
        "struggling": [
            "Allow students to use science notebooks or textbooks as references",
            "Provide word banks for key vocabulary",
            "Pre-teach key concepts the day before",
            "Pair struggling students with stronger partners",
        ],
        "advanced": [
            "Require written explanations for each answer",
            "Add a time challenge (complete in under 30 minutes)",
            "Have students create their own challenge question for each room",
            "Remove answer choices and have students solve open-ended",
        ],
    },
}
