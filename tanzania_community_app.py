# programu ya misaada ya jamii ya Kitanzania
# inaonekana yafuatayo:
# - uthibitishaji wa mtumiaji kwa kutumia nywila (password)
# - kuchambua umri kwa ajili ya kupiga kura
# - kuhesabu alama za mtihani na kutathmini daraja
# - kuhesabu mahitaji ya maji kwa kaya
# - muundo wa menyu kwa kurudia chaguzi

correct_password = "siriya123"


def login():
    attempts = 0
    while attempts < 3:
        pwd = input("Tafadhali ingiza nywila yako: ")
        if pwd == correct_password:
            print("Umeingia kwa mafanikio. Karibu!\n")
            return True
        else:
            print("Nywila si sahihi, jaribu tena.")
        attempts += 1
    print("Umekosa mara tatu; jaribu tena baada ya dakika 5.")
    return False


def check_voter_eligibility():
    try:
        age = int(input("Weka umri wako: "))
    except ValueError:
        print("Tafadhali ingiza nambari halali.")
        return
    if age >= 18:
        print("Una haki ya kupiga kura.")
    else:
        print("Hujafiki umri wa kupiga kura.")


def grade_from_score():
    try:
        score = float(input("Andika alama yako ya mtihani (0-100): "))
    except ValueError:
        print("Alama lazima iwe nambari.")
        return
    if score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    elif score >= 40:
        grade = "E"
    else:
        grade = "F"
    print(f"Umefaulu kwa alama {grade}.")


def water_need():
    try:
        households = int(input("Kumbali ya kaya (kwa nambari): "))
    except ValueError:
        print("Tafadhali ingiza nambari sahihi ya kaya.")
        return
    # tukichukua wastani wa lita 20 kwa kaya kwa siku
    liters_per_household = 20
    total = households * liters_per_household
    print(f"Kaya {households} zinahitaji lita {total} za maji kwa siku.")


def main_menu():
    while True:
        print("\n--- Menyu ya Jamii ya Tanzania ---")
        print("1. Angalia ruhusa ya kupiga kura")
        print("2. Tathmini alama ya mtihani")
        print("3. Hesabu mahitaji ya maji kwa kaya")
        print("4. Toka")
        choice = input("Chagua nambari (1-4): ")
        if choice == "1":
            check_voter_eligibility()
        elif choice == "2":
            grade_from_score()
        elif choice == "3":
            water_need()
        elif choice == "4":
            print("Asante. Kwaheri!")
            break
        else:
            print("Chaguo batili, jaribu tena.")


if __name__ == "__main__":
    print("Programu ya msaada wa jamii ya Kitanzania")
    if login():
        main_menu()
