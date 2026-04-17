from dataclasses import dataclass , field
@dataclass
class Member:
    name : str
    member_id : str
    sessions_attended : int = 0 
    calories_burned : list[int]=field(default_factory=list)
    def log_session(self, calories : int):
        self.sessions_attended+=1
        self.calories_burned.append(calories)
    
    def avg_calories(self):
        if not self.calories_burned:
            return 0.0
        return float(sum(self.calories_burned) / len(self.calories_burned))
    
@dataclass
class FitnessClass:
    class_name : str
    instructor: str
    capacity : int  # 10
    members: list[Member]= field(default_factory=list) # [m,m,m,m,m]
    enrolled: int= field(init = False, default=0) # 4
    def __post_init__(self):
        self.enrolled = len(self.members)
    
    def enroll(self, member : Member):
        if self.capacity > self.enrolled:
            self.members.append(member)
            self.enrolled+=1
            return True 
        return False
    
    def best_performer(self):
        if not self.members:
            return "No data"
        max_cal_burned = float('-inf')
        name_with_max_cal = None
        for M in self.members:
            avg = M.avg_calories()
            if avg> max_cal_burned:
                max_cal_burned = avg
                name_with_max_cal = M.name
        if name_with_max_cal is None:
            return "No data"
        return name_with_max_cal
        
    def class_stats(self):                     
        text = f"{self.class_name} ({self.instructor}):\n"
        for m in self.members:
            text += f"  {m.name} - {m.sessions_attended} sessions, avg {m.avg_calories():.1f} cal\n"
        text += f"Enrolled: {self.enrolled}/{self.capacity}"
        return text


m1 = Member("Alice", "M001")
m2 = Member("Bob", "M002")
m3 = Member("Charlie", "M003")

m1.log_session(350)
m1.log_session(420)
m1.log_session(380)
m2.log_session(500)
m2.log_session(450)
m3.log_session(300)

fc = FitnessClass("HIIT", "Coach Dana", 3)
print(fc.enroll(m1))
print(fc.enroll(m2))
print(fc.enroll(m3))
print(fc.enroll(Member("Dave", "M004")))
print(fc.enrolled)
print(fc.best_performer())
print(fc.class_stats())