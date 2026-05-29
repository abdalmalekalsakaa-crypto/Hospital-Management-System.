# Hospital Management System

class Person:
    def __init__(self, name, age, id):
        self.name = name
        self.age = age
        self.id = id

    def display_info(self):
        print(f"ID: {self.id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")



class Patient(Person):
    def __init__(self, name, age, id, disease):
        super().__init__(name, age, id)
        self.disease = disease
        self.doctor_assigned = None

    def display_info(self):
        print("\nPatient Information")
        print(f"ID: {self.id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"disease: {self.disease}")
        if  self.doctor_assigned :
            print(f"Doctor Assigned: {self.doctor_assigned.name}")
        else :
            print(f"Doctor Assigned: None")


class Doctor(Person):
    def __init__(self, name, age, id, specialization):
        super().__init__(name, age, id)
        self.specialization = specialization

    def display_info(self):
        print("\nDoctor Information")
        super().display_info()
        print(f"Specialization: {self.specialization}")






class TreeNode:
    def __init__(self, patient_id):
        self.patient_id = patient_id
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, patient_id):
        self.root = self.add(self.root, patient_id)

    def add(self, node, patient_id):
        if node is None:
            return TreeNode(patient_id)

        if patient_id < node.patient_id:
            node.left = self.add(node.left, patient_id)
        elif patient_id > node.patient_id:
            node.right = self.add(node.right, patient_id)

        return node


class Hospital:
    def __init__(self):
        self.patients_list = []
        self.doctors = []
        self.patient_tree = BinaryTree()

    def add_patient(self):
        name = input("Enter patient name: ")
        age = int(input("Enter patient age: "))
        patient_id = int(input("Enter patient ID: "))
        disease = input("Enter disease: ")

        patient = Patient(name, age, patient_id, disease)
        self.patients_list.append(patient)
        self.patient_tree.insert(patient_id)
        print("Patient added successfully.")

    def find_patient(self, patient_id):

        sorted_ids = sorted([patient.id for patient in self.patients_list])


        left = 0
        right = len(sorted_ids) - 1

        while left <= right:
            mid = (left + right) // 2

            if sorted_ids[mid] == patient_id:
                for patient in self.patients_list:
                    if patient.id == patient_id:
                        return patient
            elif patient_id < sorted_ids[mid]:
                right = mid - 1
            else:
                left = mid + 1

        return None

    def add_doctor(self):
        name = input("Enter doctor name: ")
        age = int(input("Enter doctor age: "))
        doctor_id = int(input("Enter doctor ID: "))
        specialization = input("Enter specialization: ")

        doctor = Doctor(name, age, doctor_id, specialization)
        self.doctors.append(doctor)
        print("Doctor added successfully.")

    def assign_doctor(self):
        patient_id = int(input("Enter patient ID: "))
        patient = self.find_patient(patient_id)

        if not patient:
            print("Patient not found.")
            return

        print("\nAvailable Doctors:")
        for doctor in self.doctors:
            doctor.display_info()

        doctor_id = int(input("Enter doctor ID to assign: "))

        for d in self.doctors:
            if d.id == doctor_id:
                patient.doctor_assigned = d
                print("Doctor assigned successfully.")
                return

        print("Doctor not found.")

    def show_all_patients(self):
        if len(self.patients_list) == 0:
            print("No patients found.")
            return

        for patient in self.patients_list:
            patient.display_info()


def main():
    hospital = Hospital()

    while True:
        print("\n===== Hospital Management System =====")
        print("1. Add Patient")
        print("2. Search Patient by ID")
        print("3. Add Doctor")
        print("4. Assign Doctor to Patient")
        print("5. Display All Patients")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            hospital.add_patient()

        elif choice == "2":
            patient_id = int(input("Enter patient ID: "))
            patient = hospital.find_patient(patient_id)

            if patient:
                patient.display_info()
            else:
                print("Patient not found.")

        elif choice == "3":
            hospital.add_doctor()

        elif choice == "4":
            hospital.assign_doctor()

        elif choice == "5":
            hospital.show_all_patients()

        elif choice == "0":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


main()