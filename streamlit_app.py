import random, time
import streamlit as st

st.set_page_config(page_title="SkillBridge", page_icon="🌉", layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Figtree:wght@400;600&display=swap');
.stApp p,.stApp label,.stApp input,.stApp li{font-family:'Figtree',sans-serif}
.stApp h1,.stApp h2,.stApp h3{font-family:'Bricolage Grotesque',sans-serif;letter-spacing:-.02em}
.hero{background:#17123A;border-radius:28px 28px 80px 28px;padding:2.2rem;margin-bottom:1rem;border-bottom:8px solid #FFB000}
.hero h1{color:#fff;font-size:clamp(2.2rem,6vw,4rem);margin:0}.hero p{color:#CFC8FF}
[data-testid="stMetric"]{background:#fff;border-left:6px solid #00A88F;border-radius:14px;padding:1rem}
.stButton button,.stDownloadButton button{border-radius:999px;font-weight:600}
</style><div class="hero"><h1>SkillBridge</h1><p>Campus-la irundhu career-ku oru paalam. Learn, test, apply.</p></div>""", unsafe_allow_html=True)

# format: question;correct;wrong;wrong
QUIZ = {
"Python": ["Which type is immutable?;tuple;list;dict;set","Keyword to define a function?;def;func;fun;lambda","len('AI') returns?;2;1;3;0","Which creates a dict?;{'a':1};['a',1];('a',1);{'a'}","2**3 equals?;8;6;9;5"],
"Java": ["Entry method name?;main;start;run;init","Inheritance keyword?;extends;inherits;super;using","Which is a primitive?;int;String;Integer;Array","JVM runs?;bytecode;source code;HTML;SQL","Default value of int field?;0;null;1;-1"],
"Web": ["HTML stands for?;HyperText Markup Language;HighText Machine Language;HyperTool Multi Language;Home Text Markup Language","CSS is used for?;styling;databases;servers;compiling","Largest heading tag?;h1;h6;head;title","HTTP 404 means?;not found;server error;success;redirect","Runs natively in browsers?;JavaScript;Java;C;PHP"],
"SQL": ["Read rows with?;SELECT;GET;OPEN;PULL","Filter rows with?;WHERE;ORDER BY;GROUP BY;LIMIT","Unique row identifier?;primary key;foreign key;index name;view","Count rows with?;COUNT(*);SUM(*);TOTAL();LEN()","Remove all of a table's structure?;DROP;DELETE;SELECT;UPDATE"],
"DSA": ["Stack order?;LIFO;FIFO;random;sorted","Queue order?;FIFO;LIFO;random;sorted","Binary search needs?;sorted data;a stack;unique keys only;a graph","Binary search time?;O(log n);O(n);O(n²);O(1)","BFS uses a?;queue;stack;heap;tree"],
"AI/ML": ["Labelled data is used in?;supervised learning;clustering;compression;hashing","Model memorising training data?;overfitting;underfitting;scaling;encoding","K-means is for?;clustering;regression;sorting;translation","Predicting a price is?;regression;classification;clustering;ranking","Test data is used to?;evaluate;train;label;clean"],
"Aptitude": ["20% of 150?;30;20;35;25","Next: 2, 4, 8, 16?;32;24;30;20","60 km in 1.5 h, speed?;40 km/h;45 km/h;30 km/h;90 km/h","Average of 10, 20, 30?;20;15;25;30","If 5x=45, x is?;9;8;7;10"],
"Communication": ["Good email subject is?;clear and specific;empty;all capitals;very long","Active listening means?;understanding before replying;interrupting;multitasking;staying silent always","STAR: S stands for?;Situation;Skill;Strategy;Summary","In an interview, if unsure?;say so and explain your approach;bluff;stay silent;change topic","Feedback should be?;specific;personal;vague;public always"],
}
ROLES = {"Data Analyst":["Python","SQL","Excel","Statistics","Communication"],"Web Developer":["HTML","CSS","JavaScript","Git","SQL"],"ML Engineer":["Python","Statistics","AI/ML","DSA","Git"],"Java Developer":["Java","DSA","SQL","Git","Communication"]}
ALL = sorted({s for v in ROLES.values() for s in v})
JOBS = [("Data Analyst Intern","Insight Labs","Remote","Data Analyst"),("Frontend Intern","PixelWorks","Chennai","Web Developer"),("ML Trainee","NeuroNest","Bengaluru","ML Engineer"),("Junior Java Developer","CodeHarbor","Coimbatore","Java Developer")]
ss = st.session_state
ss.setdefault("best", {}); ss.setdefault("run", 0)

t1,t2,t3,t4,t5 = st.tabs(["🏠 Dashboard","🧠 Quiz arena","💼 Opportunities","🎤 Interview spin","📁 Portfolio"])

with t1:
    name = st.text_input("Unga peyar", "Student")
    role = st.selectbox("Dream role", list(ROLES))
    skills = st.multiselect("Ungaluku theriyum skills", ALL)
    have = [s for s in ROLES[role] if s in skills]; gap = [s for s in ROLES[role] if s not in skills]
    score = len(have)*100//len(ROLES[role])
    a,b,c = st.columns(3)
    a.metric("Skill score", f"{score}%"); b.metric("Skill gaps", len(gap)); c.metric("Quizzes done", len(ss.best))
    st.progress(score/100)
    if gap:
        st.subheader("Unga 30-day roadmap")
        st.caption("Tick panna panna progress theriyum")
        done = sum(st.checkbox(f"Week {i%4+1}: {s} basics + 1 mini project", key=f"rm{role}{s}") for i,s in enumerate(gap))
        st.progress(done/len(gap))
    else: st.success("Role-ku thevaiyaana ella skills-um irukku!")

with t2:
    cat = st.selectbox("Category", list(QUIZ))
    if st.button("Start 60-second quiz", type="primary"):
        ss.run += 1; ss.quiz = cat; ss.end = time.time()+60; ss.result = None
    if "quiz" in ss:
        qs = [q.split(";") for q in QUIZ[ss.quiz]]
        def finish():
            ss.result = sum(ss.get(f"q{ss.run}_{i}") == q[1] for i,q in enumerate(qs))
            ss.best[ss.quiz] = max(ss.result, ss.best.get(ss.quiz,0))
        @st.fragment(run_every=1 if ss.result is None else None)
        def timer():
            if ss.result is None:
                left = max(0, int(ss.end-time.time()))
                st.progress(left/60, f"⏱️ {left} seconds")
                if not left: finish(); st.rerun()
        timer()
        st.subheader(ss.quiz)
        for i,q in enumerate(qs):
            opts = q[1:]; random.Random(q[0]).shuffle(opts)
            st.radio(q[0], opts, index=None, key=f"q{ss.run}_{i}", disabled=ss.result is not None)
        if ss.result is None:
            if st.button("Submit answers"):
                finish(); st.rerun()
        else:
            st.success(f"Score: {ss.result}/{len(qs)}")
            if ss.result == len(qs): st.balloons()
            with st.expander("Correct answers"):
                for q in qs: st.write(f"{q[0]} **{q[1]}**")

with t3:
    st.caption("Demo listings (sample companies)")
    find = st.text_input("Search role, company or city").lower()
    match = lambda j: sum(s in skills for s in ROLES[j[3]])*20
    hits = [j for j in sorted(JOBS, key=match, reverse=True) if find in " ".join(j).lower()]
    if not hits: st.info("Onnum kidaikala. Vera word try pannunga.")
    for j in hits:
        with st.container(border=True):
            st.subheader(j[0]); st.write(f"{j[1]}, {j[2]}")
            st.progress(match(j)/100, f"{match(j)}% match")
            if st.button("Save", key=j[0]): st.toast(f"{j[0]} saved")
            ss.setdefault("saved", set())
            if ss.get(j[0]): ss.saved.add(j[0])
    if ss.get("saved"): st.write("Saved: " + ", ".join(sorted(ss.saved)))

with t4:
    QS = ["Tell me about yourself.","Describe a bug you fixed.","Why this role?","Tell me about a team conflict.","Explain your best project to a non-tech person."]
    if st.button("🎲 Spin a question"): ss.iq = random.choice(QS)
    if "iq" in ss:
        st.subheader(ss.iq)
        ans = st.text_area("Unga answer")
        if ans:
            n = len(ans.split())
            st.info(f"{n} words. " + ("Innum detail add pannunga (60+ words)." if n<60 else "Too long, short pannunga." if n>180 else "Nalla length!"))

with t5:
    about = st.text_area("About me"); proj = st.text_area("Projects (one per line)")
    md = f"# {name}\n\nRole: {role}\n\n{about}\n\n## Skills\n{', '.join(skills)}\n\n## Projects\n" + "\n".join(f"- {p}" for p in proj.splitlines() if p)
    with st.container(border=True): st.markdown(md)
    st.download_button("Download portfolio", md, "portfolio.md")
