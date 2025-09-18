import heapq 

class Hospital:
    def __init__(self, name, max_patients=8):
        self.name = name
        self.max_patients = max_patients
        self.priority_queue = []
        self.waiting_list = []
        self.index_counter = 0

    def add_patient(self, name, age, ailment, code):
        if not name.strip() or not ailment.strip():
            print("Name and ailment cannot be empty.")
            return False
        if not isinstance(age, int) or age < 0:
            print("Age must be a non-negative integer.")
            return False
        if not isinstance(code, int) or code < 1:
            print("Priority code must be a positive integer.")
            return False

        patient = {"name": name, "age": age, "ailment": ailment, "code": code}
        if len(self.priority_queue) < self.max_patients:
            heapq.heappush(self.priority_queue, (code, self.index_counter, patient))
            self.index_counter += 1
            print(f"Patient {name} added to {self.name}.")
            return True
        else:
            self.waiting_list.append(patient)
            print(f"{self.name} is full. {name} added to waiting list.")
            return False

    def attend_next(self):
        if not self.priority_queue:
            print(f"No patients in {self.name}.")
            return 
        _, _, patient = heapq.heappop(self.priority_queue)
        print(f"Attending {patient['name']}, age {patient['age']}, ailment: {patient['ailment']}, code: {patient['code']} in {self.name}.")
        if self.waiting_list:
            next_patient = self.waiting_list.pop(0)
            heapq.heappush(self.priority_queue, (next_patient["code"], self.index_counter, next_patient))
            self.index_counter += 1
            print(f"Moved {next_patient['name']} from waiting list Quel to {self.name}.")

def get_valid_input(prompt, type_cast, condition):
    while True:
        try:
            value = type_cast(input(prompt))
            if condition(value):
                return value
            print("Invalid input. Try again.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    adult_hospital = Hospital("Adults Clinic")
    child_hospital = Hospital("Children's Hospital")

    while True:
        print("\nHospital Manager System")
        print("1. Add patient")
        print("2. Attend next patient in Adults Clinic")
        print("3. Attend next patient in Children's Hospital")
        choice = input("Enter choice (1-4): ")
        if choice == "1":
            name = input("Patient name: ")
            age = get_valid_input("Patient age: ", int, lambda x: x >= 0)
            ailment = input("Patient ailment: ")
            code = get_valid_input("Priority code (lower number = higher priority): ", int, lambda x: x > 0)
            hospital = child_hospital if age < 18 else adult_hospital
            hospital.add_patient(name, age, ailment, code)
        elif choice == "2":
            adult_hospital.attend_next()
        elif choice == "3":
            child_hospital.attend_next()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please select 1-4.")

if __name__ == "__main__":
    main()