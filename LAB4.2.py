import pyfpgrowth

transactions = [
    ['Ice', 'Coffee', 'Milk'],
    ['Milk', 'Coffee'],
    ['Ice', 'Milk', 'Water'],
    ['Milk', 'Water'],
]

FrequentPatterns =pyfpgrowth.find_frequent_patterns(transactions=transactions,support_threshold=0.2)
print(FrequentPatterns)

# Generating rules with min confidence threshold=0.2
print("Generating rules with min confidence threshold=0.2")
Rules = pyfpgrowth.generate_association_rules(patterns=FrequentPatterns,confidence_threshold=0.2)

print(Rules)
print("\nNutan Gyawali \n Symbol No: 28387")