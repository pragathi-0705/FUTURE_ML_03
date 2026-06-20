import pandas as pd
import os
import random

def create_large_synthetic_data(data_dir="data"):
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa", "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson"]

    roles = [
        {
            "title": "Software Engineer",
            "skills": ["Python", "Java", "C++", "Go", "AWS", "Docker", "Kubernetes", "SQL", "PostgreSQL", "REST APIs", "Microservices", "Agile"]
        },
        {
            "title": "Data Scientist",
            "skills": ["Python", "R", "SQL", "Machine Learning", "Deep Learning", "NLP", "scikit-learn", "TensorFlow", "PyTorch", "Pandas", "Tableau", "Data Visualization"]
        },
        {
            "title": "Frontend Developer",
            "skills": ["HTML5", "CSS3", "JavaScript", "TypeScript", "React", "Vue.js", "Angular", "Redux", "Tailwind CSS", "Bootstrap", "Git", "UI/UX"]
        },
        {
            "title": "HR Manager",
            "skills": ["Recruitment", "Onboarding", "Employee Relations", "Communication", "Leadership", "Conflict Resolution", "Labor Laws", "Talent Acquisition"]
        },
        {
            "title": "Mechanical Engineer",
            "skills": ["SolidWorks", "AutoCAD", "CAD", "Finite Element Analysis", "Prototyping", "Manufacturing", "Thermal Analysis", "Project Management"]
        }
    ]

    templates = [
        "Experienced {title} with a strong background in {s1}, {s2}, and {s3}. Proven track record of delivering high-quality results. Proficient in {s4} and {s5}. Excellent {s6} and teamwork skills.",
        "Passionate {title} specializing in {s1} and {s2}. Over 5 years of hands-on experience utilizing {s3}, {s4}, and {s5} in production environments. Strong advocate for {s6}.",
        "Results-driven {title} seeking new challenges. Deep expertise in {s1}, {s2}, and {s3}. Highly skilled in {s4} and {s5}. Known for exceptional {s6}.",
        "Recent graduate looking for an entry-level {title} position. Academic projects heavily involved {s1}, {s2}, and {s3}. Familiar with {s4} and {s5}. Highly motivated with good {s6} skills."
    ]

    resumes = []
    
    # Generate 50 resumes
    for i in range(50):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        role = random.choice(roles)
        template = random.choice(templates)
        
        # Pick 6 random skills from the role's skill pool
        chosen_skills = random.sample(role["skills"], min(6, len(role["skills"])))
        
        text = template.format(
            title=role["title"],
            s1=chosen_skills[0],
            s2=chosen_skills[1],
            s3=chosen_skills[2],
            s4=chosen_skills[3],
            s5=chosen_skills[4],
            s6=chosen_skills[5]
        )
        
        resumes.append({
            "candidate_name": name,
            "text": text
        })

    pd.DataFrame(resumes).to_csv(os.path.join(data_dir, "resumes.csv"), index=False)
    print(f"Successfully generated {len(resumes)} synthetic resumes.")

if __name__ == "__main__":
    create_large_synthetic_data()
