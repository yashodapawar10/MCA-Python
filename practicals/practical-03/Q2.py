# ==========================================
# Q2. Hospital Patient Management System
# ==========================================

import threading
import time

# Custom exception class
class PatientError(Exception):
    pass


# 1. Create a class named Patient
class Patient:
    def __init__(self, patient_id="", patient_name="", disease_name=""):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.disease_name = disease_name

    # Method to accept and validate details
    def accept(self):
        try:
            self.patient_id = input("Enter patient ID: ")
            if not self.patient_id.isdigit():
                raise PatientError("Patient ID should be numeric")

            self.patient_name = input("Enter patient name: ")
            if not self.patient_name:
                raise PatientError("Patient name should not be empty")

            self.disease_name = input("Enter disease name: ")
            if not self.disease_name:
                raise PatientError("Disease name should not be empty")

            return True
        except PatientError as e:
            print("Error:", e)
            return False

    def registration(self):  # 3. registration thread target method
        print("\n[Registration thread started]")
        print(f"Patient ID: {self.patient_id}")
        print(f"Patient Name: {self.patient_name}")
        print(f"Disease Name: {self.disease_name}")
        print("Status : Patient registered successfully")

    def consultation(self):  # 4. consultation thread target method
        time.sleep(1)  # small delay so registration prints first
        print("\n[Consultation thread started]")
        print(f"Consulting {self.patient_name} for {self.disease_name}...")
        print("Status: Consultation completed")


# Main execution
P = Patient()
if P.accept():
    # 2. Create two threads
    t1 = threading.Thread(target=P.registration)
    t2 = threading.Thread(target=P.consultation)

    # start both threads
    t1.start()
    t2.start()

    # wait for both threads to finish
    t1.join()
    t2.join()