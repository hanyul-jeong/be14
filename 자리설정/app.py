import random
from flask import Flask, render_template

def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')

    student_list = [
    "강지민",
    "강현정",
    "권효준",
    "김기훈",
    "김민규",
    "김민주",
    "김사무엘",
    "김성열",
    "김재진",
    "김주현",
    "김준호",
    "박성우",
    "박정현",
    "방재현",
    "배창윤",
    "송호창",
    "양민석",
    "이건우",
    "이성현",
    "이시영",
    "이아진",
    "이재현",
    "이태민",
    "이현직",
    "장성규",
    "정대기",
    "정지우",
    "조우석",
    "최건희",
    "최재흥",
    "한아름누리",
    "황준호"
]


    def create_group_html(group_num, students):
        return f"""<div class="group">
            <div class="group-title">{group_num}조 ({len(students)}명)</div>
            <div class="members">{', '.join(students)}</div>
        </div>"""


    @app.route("/")
    def index():
        shuffled = student_list[:]
        random.shuffle(shuffled)
        groups_html = ""
        students_per_group = 8
        total = 0
        for i in range(10):
            start = i * students_per_group
            end = start + students_per_group
            group = shuffled[start:end]
            if not group:
                break
            total += len(group)
            groups_html += create_group_html(i + 1, group)

        return render_template('index.html', group_html=groups_html, total_students=total)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, use_reloader=True, extra_files=['templates/index.html', 'static/styles.css'])