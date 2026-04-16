import time
from extract_starwars import extract_people_page
from transform_starwars import transform_characters
from load_starwars import load_raw_characters, load_transformed_characters

start_time = time.time()
total_extracted = 0
total_raw_loaded = 0
total_clean_loaded = 0

print("===== PAGE 1 ETL =====")
page_1 = extract_people_page(1)
if page_1 is None:
    print("[EXTRACT] Error: Failed to fetch page_1, skipping...")
else:
    print("[EXTRACT] Extracted page 1")
    total_extracted += len(page_1)

    # LOAD BRONZE LAYER
    raw_loaded_1 = load_raw_characters(page_1)
    total_raw_loaded += raw_loaded_1
    print("[LOAD] Loaded raw page 1")

    # TRANSFORM RAW PAGE 1: SILVER LAYER
    transformed = transform_characters(page_1)
    print("[TRANSFORM] Transformed raw page 1")

    # LOAD CLEANED PAGE 1: GOLD LAYER
    clean_loaded_1 = load_transformed_characters(transformed)
    total_clean_loaded += clean_loaded_1
    print("[LOAD] Loaded cleaned page 1")

    print("===== Page 1 ELT COMPLETED =====")

print("\n")
print("===== PAGE 2 ETL =====")

page_2 = extract_people_page(2)
if page_2 is None:
    print("[EXTRACT] Error: Failed to fetch page_2, skipping...")
else:
    print("[EXTRACT] Extracted page 2")
    total_extracted += len(page_2)

    # LOAD BRONZE LAYER
    raw_loaded_2 = load_raw_characters(page_2)
    total_raw_loaded += raw_loaded_2
    print("[LOAD] Loaded raw page 2")

    # TRANSFORM RAW PAGE 2: SILVER LAYER
    transformed = transform_characters(page_2)
    print("[TRANSFORM] Transformed raw page 2")

    # LOAD CLEANED PAGE 2: GOLD LAYER
    clean_loaded_2 = load_transformed_characters(transformed)
    total_clean_loaded += clean_loaded_2
    print("[LOAD] Loaded cleaned page 2")

    print("===== Page 2 ELT COMPLETED =====")

end_time = time.time()
elapsed_seconds = end_time - start_time

print("\n[SUMMARY]")
print(f"Total records extracted: {total_extracted}")
print(f"Total raw records loaded (bronze): {total_raw_loaded}")
print(f"Total clean records loaded (gold): {total_clean_loaded}")
print(f"Total time: {elapsed_seconds:.2f} seconds")

