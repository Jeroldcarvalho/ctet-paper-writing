import json
Q = [
("LCM of 12, 18 and 30 is:", "180", ["90","360","60"], "12 = 2²×3, 18 = 2×3², 30 = 2×3×5 → LCM = 2²×3²×5 = 180."),
("The value of (−3)³ is:", "−27", ["27","−9","9"], "(−3)×(−3)×(−3) = −27. An odd power of a negative number is negative."),
("A number is divisible by 9 if:", "The sum of its digits is divisible by 9", ["Its last digit is 9","Its last two digits are divisible by 9","It is divisible by 3"], "Divisibility rule of 9: the sum of the digits must be divisible by 9 (for example 729 → 7+2+9 = 18)."),
("Simple interest on ₹5,000 at 8% per annum for 3 years is:", "₹1,200", ["₹1,000","₹1,500","₹1,800"], "SI = P×R×T/100 = 5000×8×3/100 = ₹1,200."),
("The sum of the interior angles of a hexagon is:", "720°", ["540°","900°","1080°"], "Sum = (n − 2)×180° = (6 − 2)×180° = 720°."),
("If 3x − 7 = 11, then x =", "6", ["3","8","−6"], "3x = 11 + 7 = 18 → x = 6."),
("Area of a circle of radius 7 cm (take π = 22/7) is:", "154 cm²", ["44 cm²","148 cm²","308 cm²"], "Area = πr² = 22/7 × 7 × 7 = 154 cm². (44 cm is the circumference.)"),
("The mean of 4, 8, 6, 10 and 12 is:", "8", ["6","7","10"], "Mean = (4+8+6+10+12)/5 = 40/5 = 8."),
("₹720 is divided between A and B in the ratio 4 : 5. B's share is:", "₹400", ["₹320","₹360","₹450"], "Total parts = 9; one part = 720/9 = 80; B = 5×80 = ₹400."),
("Which of these is NOT a rational number?", "√2", ["−3/4","0","0.25"], "√2 cannot be written as p/q (its decimal never ends or repeats), so it is irrational."),
("According to Van Hiele, a child who recognises a square only by its overall appearance is at which level?", "Visualisation", ["Analysis","Informal deduction","Rigour"], "Van Hiele Level 0 = Visualisation: shapes are recognised as a whole by how they look, not by their properties."),
("The best way to introduce fractions in Class 6 is:", "Using real-life examples and concrete objects, such as sharing a roti", ["Making students memorise the definition","Starting with the rules for adding fractions","Giving a worksheet of 50 sums"], "Moving from concrete to abstract: real-life sharing builds the concept before any rules."),
("A student writes 3/4 + 1/2 = 4/6. This error shows:", "A conceptual misunderstanding of fractions", ["A careless mistake","Weak memory","Lack of practice of tables"], "Adding numerators and denominators separately is a common misconception. The teacher should rebuild the concept, for example with fraction strips."),
("According to NCF 2005, the main goal of mathematics education is:", "Mathematisation of the child's thinking", ["Doing fast calculations","Memorising formulas","Preparing for competitive exams"], "NCF 2005: the narrow aim is useful skills, and the higher aim is to develop the child's ability to think and reason mathematically."),
("Which of these is an open-ended question?", "Draw as many different shapes as you can with an area of 12 square units", ["What is 7 × 8?","Find the LCM of 4 and 6","Find the area of a rectangle with sides 5 cm and 3 cm"], "Open-ended questions have many correct answers and encourage creative, divergent thinking."),
("Which of these is a chemical change?", "Rusting of iron", ["Melting of ice","Dissolving sugar in water","Tearing of paper"], "Rusting forms a new substance (iron oxide) and can't easily be reversed, so it's a chemical change. The others are physical changes."),
("The structural and functional unit of the kidney is the:", "Nephron", ["Neuron","Alveolus","Ureter"], "Each kidney has about a million nephrons, which filter the blood. Neuron = nerve cell, alveolus = lung."),
("The pH of a neutral solution, such as pure water, is:", "7", ["0","1","14"], "pH 7 = neutral, below 7 = acidic, above 7 = basic."),
("Scurvy is caused by a deficiency of:", "Vitamin C", ["Vitamin A","Vitamin D","Vitamin K"], "Vitamin C deficiency causes scurvy (bleeding gums). A = night blindness, D = rickets, K = poor blood clotting."),
("The SI unit of force is the:", "Newton", ["Joule","Watt","Pascal"], "Force is measured in newtons (N). Joule = energy, watt = power, pascal = pressure."),
("The image formed by a plane mirror is:", "Virtual, erect and the same size as the object", ["Real and inverted","Virtual and magnified","Real and diminished"], "A plane mirror forms a virtual, erect, same-size image that is laterally inverted (left and right swap)."),
("During photosynthesis, plants release:", "Oxygen", ["Carbon dioxide","Nitrogen","Hydrogen"], "6CO₂ + 6H₂O → (sunlight, chlorophyll) → C₆H₁₂O₆ + 6O₂. Oxygen is released."),
("Which non-metal is a liquid at room temperature?", "Bromine", ["Mercury","Iodine","Sodium"], "Bromine is the only liquid non-metal. Mercury is liquid too, but it is a metal."),
("Sound travels fastest through:", "Steel", ["Air","Water","Vacuum"], "Sound is fastest in solids, slower in liquids, slowest in gases, and cannot travel through a vacuum."),
("Which part of the cell is called its 'powerhouse'?", "Mitochondria", ["Nucleus","Ribosome","Golgi body"], "Mitochondria carry out cellular respiration and release energy (ATP)."),
("The best way to teach that plants need sunlight to make food is to:", "Have children do an experiment, keeping one plant in light and one in the dark, and observe", ["Read the chapter aloud","Write the answer on the board for children to copy","Show a diagram and ask children to memorise it"], "Science is learnt best by doing: hands-on experiments build understanding and process skills."),
("The main purpose of practical work in upper-primary science is to:", "Develop process skills such as observing, predicting and experimenting", ["Finish the syllabus faster","Keep children busy","Prepare children only for exams"], "Practical work develops scientific process skills and a spirit of inquiry."),
("A child believes that heavier objects always fall faster. The teacher should:", "Let children test the idea with a simple activity and discuss the results", ["Tell the child the belief is wrong and move on","Ignore it, as it isn't in the syllabus","Make the child copy the correct answer five times"], "Children's misconceptions are best addressed through inquiry, so they change their own ideas based on evidence."),
("Concept maps are used in science teaching mainly to:", "Show the relationships between different concepts", ["Draw maps of countries","Test children's handwriting","Replace experiments"], "A concept map visually links ideas, which helps meaningful learning and assessment of understanding."),
("When assessing a science project, the teacher should focus MOST on:", "The process followed and the child's understanding", ["Only how attractive the final model looks","The cost of the materials used","Whether the parents helped"], "Assessment should value the process: questioning, planning, observing and explaining. It should not judge only the final product."),
]
assert len(Q)==30
t = "BCADBADCBD" "BACDC" "ADBACBADCA" "ADBCA"
assert len(t)==30
from collections import Counter; print(Counter(t))
rows=[]; key=[]
for i,(q,c,w,e) in enumerate(Q):
    p="ABCD".index(t[i]); o=list(w); o.insert(p,c)
    rows.append([q]+o); key.append([t[i],e])
json.dump({"rows":rows,"key":key},open("../data/ms.json","w"),ensure_ascii=False)
