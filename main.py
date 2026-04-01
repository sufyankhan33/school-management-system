from database import SessionLocal, engine
import models

# Tables create karna
models.Base.metadata.create_all(bind=engine)

def add_student_interactive():
    db = SessionLocal()
    print("\n--- School Result Entry System ---")
    
    while True:
        name = input("\nStudent Name (ya 'exit' likhein khatam karne ke liye): ")
        if name.lower() == 'exit':
            break
            
        try:
            roll = int(input("Roll Number: "))
            marks = int(input("Marks (0-100): "))
            
            # Grade Calculation
            if marks >= 80: grade = "A+"
            elif marks >= 60: grade = "B"
            else: grade = "C"
            
            # Database mein save karna
            new_student = models.Student(name=name, roll_no=roll, marks=marks, grade=grade)
            db.add(new_student)
            db.commit()
            print(f"✅ {name} ka record successfully save ho gaya!")
            
        except Exception as e:
            db.rollback()
            print(f"❌ Error: Roll number shayad pehle se majood hai ya galat input hai.")
            
    db.close()
    print("System band ho raha hai. Allah Hafiz!")

if __name__ == "__main__":
    add_student_interactive()
    