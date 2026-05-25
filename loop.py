peoples={

   "Alice":{"Python":80, "Java":85,
        "C++":70 ,
        "JavaScript":91, 
        "SQL":99},
   "Bob": {"Python":85, "Java":80, "C++":75, "JavaScript":90, "SQL":95},
   "Charlie": {"Python":70, "Java":75, "C++":80, "JavaScript":85, "SQL":90},
   "David": {"Python":80, "Java":85, "C++":70, "JavaScript":91, "SQL":99},
   "Eve": {"Python":85, "Java":80, "C++":75, "JavaScript":90, "SQL":95}
}
for person in peoples:
    print(f"skills of {person} are: ")
    for skills in peoples[person]:
        print(f" - {skills}=> {peoples[person][skills]}")