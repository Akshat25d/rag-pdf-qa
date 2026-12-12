from vectorstore import load_index

TEST_SET = [
    # easy: the question uses the PDF's own words
    {"question": "Who founded Nimbus Labs?", "expected": "Meera Kapoor and Daniel Brandt"},
    {"question": "What are the core working hours?", "expected": "10:00 AM to 4:00 PM"},
    {"question": "Who chairs the monthly security review?", "expected": "Rohan Iyer"},
    {"question": "How often must passwords be changed?", "expected": "changed every 90 days"},

    # paraphrased: different words from the PDF
    {"question": "Can I work from home all the time?", "expected": "Level 5 or above"},
    {"question": "If I join in November, do I get that year's bonus?", "expected": "after 30 September"},
    {"question": "How quickly must I report a lost laptop?", "expected": "within 1 hour"},
    {"question": "When will I get my final pay after leaving?", "expected": "within 45 days"},

    # table rows, and easy to confuse with a similar row
    {"question": "How many days of paid time off do I get a year?", "expected": "Paid time off (PTO) 24"},
    {"question": "How much leave does the non-primary parent get after a baby?", "expected": "(secondary caregiver) 8 weeks"},
    {"question": "What is the hotel limit per night in the USA?", "expected": "USD 220 per night"},
    {"question": "How many public holidays do Pune employees get?", "expected": "13 public holidays"},
    {"question": "What is the home-office allowance for Austin employees?", "expected": "USD 500"},
    {"question": "What is the notice period for L5 and above?", "expected": "90 days for L5 and above"},

    # details from the middle or end of a page
    {"question": "When is a medical certificate needed for sick leave?", "expected": "longer than 2 consecutive days"},
    {"question": "How far ahead must I ask for more than 5 days of PTO?", "expected": "at least 3 weeks in advance"},
    {"question": "When is the annual bonus paid?", "expected": "first week of March"},
    {"question": "How long is a performance improvement plan?", "expected": "60-day Performance Improvement Plan"},
    {"question": "How long does it take to move from L3 to L4?", "expected": "2 to 3 years"},
]


def normalize(text):                       # tables break lines oddly, so flatten spaces
    return " ".join(text.split()).lower()


def hit_rate(store, k, show_misses=False):
    hits = 0
    for item in TEST_SET:
        docs = store.similarity_search(item["question"], k=k)
        found = any(normalize(item["expected"]) in normalize(d.page_content) for d in docs)
        hits += found
        if show_misses and not found:
            print("  MISS:", item["question"])
    return hits / len(TEST_SET)


if __name__ == "__main__":
    store = load_index()
    hit_rate(store, 1, show_misses=True)
    for k in (1, 2, 3, 4, 5):
        print(f"k={k}: hit rate {hit_rate(store, k):.0%}")



print("questions:", len(TEST_SET))
