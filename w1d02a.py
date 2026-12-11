# 4
# Mahi,Riya
# Karan,Sujal
# 6
chess  = ["Sujal", "Riya", "Karan", "Riya", "Mahi"]
coding = ["Mahi", "Tushar", "Riya", "Virendra", "Tushar"]

uchess = set(chess)
ucoding = set(coding)
print(len(uchess))
print(sorted(uchess&ucoding))
print(sorted(uchess-ucoding))
print(len(uchess | ucoding))
