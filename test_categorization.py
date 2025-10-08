#!/usr/bin/env python3
"""
Test transaction categorization logic
"""

def categorize_transaction(description: str) -> str:
    """Categorize transaction based on merchant name"""
    if not description:
        return "Uncategorized"

    description_upper = description.upper()

    # Transport
    if any(keyword in description_upper for keyword in [
        'ESSO', 'SHELL', 'PETROL', 'GAS', 'FUEL', 'PARKING', 'TAXI', 'UBER', 'CAREEM'
    ]):
        return 'Transport'

    # Food & Dining
    if any(keyword in description_upper for keyword in [
        'RESTAURANT', 'CAFE', 'COFFEE', 'STARBUCKS', 'MCDONALD', 'KFC', 'PIZZA', 'FOOD'
    ]):
        return 'Food & Dining'

    # Shopping
    if any(keyword in description_upper for keyword in [
        'UNIQLO', 'ZARA', 'H&M', 'SHOPPING', 'RETAIL', 'STORE', 'MALL'
    ]):
        return 'Shopping'

    # Entertainment
    if any(keyword in description_upper for keyword in [
        'TOURISM', 'CINEMA', 'ENTERTAINMENT', 'MUSEUM', 'PARK', 'HOTEL'
    ]):
        return 'Entertainment'

    # Bills & Utilities
    if any(keyword in description_upper for keyword in [
        'ETISALAT', 'DU', 'DEWA', 'UTILITY', 'BILL', 'INTERNET', 'PHONE'
    ]):
        return 'Bills & Utilities'

    # Education
    if any(keyword in description_upper for keyword in [
        'SCHOOL', 'NURSERY', 'UNIVERSITY', 'EDUCATION', 'COURSE'
    ]):
        return 'Education'

    # Transfer
    if any(keyword in description_upper for keyword in [
        'TRANSFER', 'ZAKAT', 'ONLINE BANKING', 'PAYMENT TO', 'PYMT'
    ]):
        return 'Transfer'

    # Healthcare
    if any(keyword in description_upper for keyword in [
        'HOSPITAL', 'CLINIC', 'PHARMACY', 'MEDICAL', 'DOCTOR', 'HEALTH'
    ]):
        return 'Healthcare'

    # Groceries
    if any(keyword in description_upper for keyword in [
        'SUPERMARKET', 'GROCERY', 'MARKET'
    ]):
        return 'Groceries'

    return 'Uncategorized'


# Test cases from actual Lean API data
test_cases = [
    ("ESSO CONVENIENCE 37897 WEST VANCOUVE CAN", "Transport"),
    ("ABU DHABI TOURISM AUTHORI DUBAI ARE", "Entertainment"),
    ("ONLINE BANKING TRANSFER TO - 3XXXXXXXXXXX1 ZAKAT BNK REF NO - BK48522948", "Transfer"),
    ("KIDS CARE NURSERY DMCC DUBAI ARE", "Education"),
    ("EP*ADAPOSTULSPERANTA.R BUCURESTI ROM", "Uncategorized"),
    ("UNIQLO (EUROPE) LTD OXFORD ST FLA GBR", "Shopping"),
    ("ONLINE BANKING PYMT-TEL ETISALAT NO.-0*******5 BNK REF.-7********1", "Bills & Utilities"),
    ("SHELL PETROL STATION DUBAI", "Transport"),
    ("STARBUCKS COFFEE SHOP", "Food & Dining"),
    ("DUBAI INTERNATIONAL HOSPITAL", "Healthcare"),
    ("CARREFOUR SUPERMARKET", "Groceries"),
    ("RANDOM MERCHANT NAME", "Uncategorized"),
]


def run_tests():
    """Run categorization tests"""
    print("="*80)
    print("🧪 Testing Transaction Categorization Logic")
    print("="*80)
    print()

    passed = 0
    failed = 0
    failed_cases = []

    for description, expected_category in test_cases:
        predicted_category = categorize_transaction(description)

        # Get icon for category
        icons = {
            'Transport': '🚗',
            'Food & Dining': '🍽️',
            'Shopping': '🛍️',
            'Entertainment': '🎬',
            'Bills & Utilities': '💡',
            'Education': '📚',
            'Healthcare': '🏥',
            'Transfer': '💸',
            'Groceries': '🛒',
            'Uncategorized': '❓'
        }
        icon = icons.get(predicted_category, '📌')

        if predicted_category == expected_category:
            print(f"✅ {icon} {predicted_category:20} | {description[:60]}")
            passed += 1
        else:
            print(f"❌ Expected: {expected_category:15} Got: {predicted_category:15} | {description[:50]}")
            failed += 1
            failed_cases.append((description, expected_category, predicted_category))

    # Summary
    print()
    print("="*80)
    print("📊 Test Results")
    print("="*80)
    print(f"Total Tests: {len(test_cases)}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"Success Rate: {(passed/len(test_cases)*100):.1f}%")
    print()

    if failed_cases:
        print("Failed Cases:")
        for desc, expected, got in failed_cases:
            print(f"  • {desc[:50]}")
            print(f"    Expected: {expected}, Got: {got}")
            print()

    # Category distribution
    print("="*80)
    print("📈 Sample Category Distribution")
    print("="*80)

    from collections import Counter
    categories = [categorize_transaction(desc) for desc, _ in test_cases]
    category_counts = Counter(categories)

    for category, count in sorted(category_counts.items(), key=lambda x: x[1], reverse=True):
        icon = icons.get(category, '📌')
        percentage = (count / len(test_cases)) * 100
        bar = '█' * int(percentage / 5)
        print(f"{icon} {category:20} {count:2} ({percentage:5.1f}%) {bar}")

    print()
    print("✅ Categorization test completed!")


if __name__ == "__main__":
    run_tests()
