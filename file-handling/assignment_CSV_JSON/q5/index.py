# Problem statement: Store the given Python dictionary in profile.json using readable indentation.

import json
profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}

with open("profile.json","w") as file:
    output=json.dump(profile,file,indent=4,ensure_ascii=False)
     