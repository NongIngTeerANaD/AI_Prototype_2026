from flask import Flask, flash, redirect, request, render_template, make_response, url_for, jsonify
import json
import sys
import json

app = Flask(__name__)

@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Teeranad"

@app.route("/aiprototype")
def HelloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""


# ---------- CV data (แก้ไขข้อมูลได้ที่นี่ที่เดียว) ----------
CV = {
    "name": "Teeranad Khorom",
    "headline": "Statistics Student (Statistical Science) | AI, Clinical Data & Health Informatics",
    "location": "Khon Kaen, Thailand",
    "school": "Faculty of Science, Khon Kaen University",
    "initials": "TK",
    "about": (
        "นักศึกษาสถิติชั้นปีที่ 4 (Statistical Science) คณะวิทยาศาสตร์ มหาวิทยาลัยขอนแก่น "
        "สนใจงานที่อยู่ระหว่าง AI, ข้อมูลทางคลินิก และ Health Informatics "
        "มีประสบการณ์ทำโปรเจกต์ทั้งงานวิชาการและงานแข่งขัน ตั้งแต่การวิเคราะห์ข้อมูล "
        "Machine Learning / Deep Learning การพยากรณ์ Data Warehouse ไปจนถึงการสร้าง Dashboard "
        "และเว็บแอปด้วย Python"
    ),
    "experience": [
        {
            "title": "Researcher / Developer — IN-Cube",
            "org": "Faculty of Science, Khon Kaen University",
            "period": "Competition project",
            "desc": "ระบบ AI สนับสนุนการตัดสินใจทางคลินิกสำหรับการปรับขนาดอินซูลินแบบเฉพาะบุคคล "
                    "(Precision Insulin Management) ทำงานร่วมกับทีมนักศึกษาและอาจารย์ที่ปรึกษา",
        },
        {
            "title": "Academic Team — Datahub Camp (School to STAT 2569)",
            "org": "Khon Kaen University",
            "period": "Event",
            "desc": "ฝ่ายวิชาการ ค่ายให้ความรู้ด้าน Data Science แก่นักเรียนมัธยมปลาย จัดที่ มข.",
        },
        {
            "title": "Research — Outlier Detection in Poisson Regression",
            "org": "Statistics, KKU",
            "period": "Research project",
            "desc": "เปรียบเทียบวิธีตรวจจับค่าผิดปกติ (Scaled MST, CMD) ด้วยการจำลอง (Simulation) ใน Python/R",
        },
    ],
    "education": [
        {
            "school": "Khon Kaen University",
            "degree": "Bachelor of Science — Statistics (Statistical Science)",
            "period": "Year 4 (current)",
            "desc": "Faculty of Science",
        }
    ],
    "projects": [
        {"name": "IN-Cube", "tags": ["AI", "Health", "Clinical Data"],
         "desc": "AI clinical decision support สำหรับ precision insulin management"},
        {"name": "AIDA-GDM 2026", "tags": ["ML", "Health"],
         "desc": "โปรเจกต์ Machine Learning: การแบ่งชุดข้อมูลและตารางสรุปโมเดล"},
        {"name": "AIDSST Jobs Dashboard", "tags": ["Dashboard", "Python", "Plotly"],
         "desc": "Dashboard ตลาดงานและช่องว่างทักษะของบัณฑิต AI / Data Science / Statistics"},
        {"name": "Thai Tourism & Provincial Economy Dashboard", "tags": ["Dashboard", "Team"],
         "desc": "แดชบอร์ดท่องเที่ยวและเศรษฐกิจรายจังหวัด (โปรเจกต์ทีม)"},
        {"name": "Forecasting Project", "tags": ["Forecasting", "Colab"],
         "desc": "พยากรณ์ราคามะนาวร่วมกับราคาน้ำมัน (EPPO) ใน Google Colab"},
        {"name": "LendingClub Default Prediction", "tags": ["ML", "Big Data"],
         "desc": "ทำนายการผิดนัดชำระเงินกู้ (Big Data Analytics Part 2)"},
        {"name": "Project2-DL (Kaggle)", "tags": ["Deep Learning"],
         "desc": "Image classification ด้วย Deep Learning บน Kaggle"},
        {"name": "Hotel / Sakila Data Warehouse", "tags": ["SQL", "Data Warehouse"],
         "desc": "ออกแบบ Data Warehouse (OLTP → OLAP) จากฐานข้อมูล Sakila พร้อม ER diagram"},
        {"name": "Text Analytics for Business Insight", "tags": ["NLP", "Colab"],
         "desc": "โปรเจกต์วิชา Data Warehouse and Big Data Analytics"},
        {"name": "Project Cupid", "tags": ["AI", "Web App"],
         "desc": "เว็บแอป AI ช่วยร่างข้อความทักทายพร้อมตัวประเมิน “cringe score”"},
    ],
    "skills": [
        {"name": "Python", "cat": "Programming"},
        {"name": "R", "cat": "Programming"},
        {"name": "SQL", "cat": "Programming"},
        {"name": "Flask", "cat": "Programming"},
        {"name": "Machine Learning", "cat": "Data & AI"},
        {"name": "Deep Learning", "cat": "Data & AI"},
        {"name": "Forecasting", "cat": "Data & AI"},
        {"name": "Text Analytics", "cat": "Data & AI"},
        {"name": "Statistical Modeling", "cat": "Data & AI"},
        {"name": "Plotly", "cat": "Visualization"},
        {"name": "Dashboard Design", "cat": "Visualization"},
        {"name": "Data Warehouse", "cat": "Data & AI"},
        {"name": "Google Colab", "cat": "Tools"},
        {"name": "Jupyter Notebook", "cat": "Tools"},
        {"name": "Kaggle", "cat": "Tools"},
        {"name": "GitHub", "cat": "Tools"},
    ],
    "languages": [{"name": "Thai"}, {"name": "English"}],
}


@app.route("/TeeranadCV")
def teeranad_cv():
    return render_template("cv.html", cv=CV)


@app.route('/receive_get', methods=['GET'])
def web_service_API_GET():
    msg = request.args.get('msg')
    name = request.args.get('name')
    print(f'the input message from GET is {msg} from {name}.')
    return f'{msg} from {name} received !'

@app.route('/receive_post', methods=['POST'])
def web_service_API_POST():
    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload)  # แปลงข้อความเป็น json

    print(inmessage)

    json_data = json.dumps({'y': 'received!'})  # ส่งกลับไปว่าได้รับแล้ว
    return json_data


@app.route("/api/TeeranadCV")  # ส่งข้อมูล CV เป็น JSON ให้ JavaScript ดึงไปใช้
def teeranad_cv_api():
    return jsonify(CV)

messages = []


@app.route('/send', methods=['POST'])
def send_message():
    data = json.loads(request.data.decode('utf-8'))
    messages.append({'name': data.get('name'), 'msg': data.get('msg')})
    return jsonify({'y': 'received!'})


@app.route('/messages', methods=['GET'])
def get_messages():
    return jsonify(messages)

if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=False, port=5003)