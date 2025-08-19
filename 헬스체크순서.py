import random

students = [
    "강지민", "강현정", "권효준", "김기훈", "김민규", "김민주", "김사무엘", "김성열", "김재진", "김주현",
    "김준호", "박성우", "박정현", "방재현", "배창윤", "송호창", "양민석", "이건우", "이성현", "이시영",
    "이아진", "이태민", "이현직", "장성규", "정대기", "조우석", "최건희", "최재흥", "한아름누리", "황준호"
]

dates = [20, 21, 22, 25, 26, 27, 28, 29]

random.shuffle(students)

base = len(students) // len(dates)   # 3명
extra = len(students) % len(dates)   # 6명

date_to_students = {}
idx = 0

for i, d in enumerate(dates):
    count = base + (1 if i < extra else 0)
    date_to_students[d] = students[idx: idx + count]
    idx += count

schedule = {}
for d, slist in date_to_students.items():
    for s in slist:
        schedule[s] = d

print("학생별 배정 결과")
for student in sorted(schedule.keys()):   # 가나다순 정렬
    print(f"{student} → {schedule[student]}일")

print("\n날짜별 배정 결과")
for d in dates:
    print(f"\n{d}일 상담:")
    for s in date_to_students[d]:
        print(f" - {s}")