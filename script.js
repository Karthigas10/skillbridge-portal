const quizzes={
"Programming Basics":[
["Which keyword defines a function in Python?",["func","def","function","define"],1],
["Which data structure uses FIFO?",["Stack","Queue","Tree","Graph"],1],
["What does HTML stand for?",["Hyper Text Markup Language","High Transfer Machine Language","Hyperlink Text Management Language","Home Tool Markup Language"],0],
["Which symbol is used for comments in Python?",["//","#","<!--","**"],1],
["Which language is primarily used for styling web pages?",["HTML","CSS","SQL","Python"],1]
],
"Aptitude & Reasoning":[
["If 5 workers finish a task in 10 days, how many worker-days are required?",["15","25","50","100"],2],
["What is 20% of 250?",["25","40","50","75"],2],
["Find the next number: 2, 4, 8, 16, ?",["20","24","30","32"],3],
["A train travels 60 km in 1.5 hours. Speed?",["30 km/h","40 km/h","45 km/h","90 km/h"],1],
["If CAT is coded as DBU, DOG is coded as?",["EPH","EOG","FPH","DPH"],0]
],
"SQL & Database":[
["Which SQL command retrieves data?",["GET","SELECT","FETCHALL","OPEN"],1],
["Which clause filters rows?",["ORDER BY","GROUP BY","WHERE","SORT"],2],
["A primary key must be:",["Duplicate","Unique","Optional only","Text only"],1],
["Which command adds a new row?",["INSERT","ADD","CREATE","APPEND"],0],
["Which function counts rows?",["SUM()","TOTAL()","COUNT()","ROWS()"],2]
],
"Web Development":[
["Which tag creates a hyperlink?",["<link>","<a>","<href>","<url>"],1],
["Which CSS property changes text color?",["font-color","text-color","color","foreground"],2],
["JavaScript is mainly used to add:",["Structure","Interactivity","Database tables","Server hardware"],1],
["Which is a JavaScript framework/library?",["React","MySQL","Linux","Apache"],0],
["Responsive design mainly helps websites work on:",["Only desktops","Only servers","Different screen sizes","Only printers"],2]
],
"AI & Machine Learning":[
["What does AI stand for?",["Automated Internet","Artificial Intelligence","Advanced Interface","Applied Integration"],1],
["Which is a supervised learning task?",["Classification","Random guessing","Data deletion","File compression"],0],
["Which language is widely used in ML?",["Python","HTML","CSS","XML"],0],
["Training data is used to:",["Teach a model patterns","Delete models","Design logos","Format disks"],0],
["A model's accuracy measures:",["Correct predictions proportion","Training time only","File size","CPU temperature"],0]
],
"Communication Skills":[
["Which is best in a professional email?",["Clear subject line","All caps","No greeting","Very long paragraphs"],0],
["Active listening means:",["Interrupting","Ignoring","Understanding and responding","Talking continuously"],2],
["Which is professional?",["Could you please clarify?","You are wrong!","Whatever.","Do it now."],0],
["Good teamwork requires:",["Communication","Isolation","Competition only","Silence"],0],
["A presentation should generally be:",["Clear and structured","Random","Unreadable","Without a conclusion"],0]
],
"Cyber Security":[
["What does phishing try to do?",["Steal information","Improve Wi-Fi","Compress files","Print documents"],0],
["A strong password should be:",["Short","Predictable","Unique and complex","Your name"],2],
["2FA adds:",["An extra verification step","A second monitor","More storage","A faster CPU"],0],
["HTTPS helps protect:",["Data in transit","Keyboard hardware","Screen brightness","Battery health"],0],
["Malware means:",["Malicious software","Mail software","Manual hardware","Managed learning"],0]
],
"Soft Skills Challenge":[
["A good way to resolve conflict is to:",["Listen and discuss","Shout","Ignore forever","Blame someone"],0],
["Time management starts with:",["Prioritizing tasks","Doing nothing","Avoiding deadlines","Multitasking everything"],0],
["Leadership includes:",["Helping a team reach goals","Giving orders only","Avoiding responsibility","Working alone"],0],
["Adaptability means:",["Adjusting to change","Rejecting change","Avoiding learning","Ignoring feedback"],0],
["Constructive feedback should be:",["Specific and respectful","Personal and insulting","Vague","Publicly humiliating"],0]
]
};

const grid=document.getElementById("quizGrid");
Object.keys(quizzes).forEach(name=>{
 const d=document.createElement("div"); d.className="quiz-card";
 d.innerHTML=`<span class="pill">5 Questions</span><h3>${name}</h3><p>Test your skills and get instant performance insights.</p><button onclick="startQuiz('${name}')">Start Quiz</button>`;
 grid.appendChild(d);
});
let current=[],qi=0,score=0,selected=null,timerInt,timeLeft;
function startQuiz(name){
 current=quizzes[name];qi=0;score=0;selected=null;
 document.getElementById("quizTitle").textContent=name;
 document.getElementById("quizArea").classList.remove("hidden");
 grid.classList.add("hidden"); renderQuestion();
 timeLeft=120; clearInterval(timerInt); timerInt=setInterval(()=>{timeLeft--;document.getElementById("timer").textContent="⏱ "+timeLeft+"s";if(timeLeft<=0)finishQuiz()},1000);
}
function renderQuestion(){
 selected=null;const q=current[qi];
 document.getElementById("questionCount").textContent=`Question ${qi+1} of ${current.length}`;
 document.getElementById("quizProgress").style.width=((qi)/current.length*100)+"%";
 document.getElementById("question").textContent=q[0];
 document.getElementById("options").innerHTML=q[1].map((x,i)=>`<button class="option" onclick="selectOption(${i})">${String.fromCharCode(65+i)}. ${x}</button>`).join("");
 document.getElementById("nextBtn").textContent=qi===current.length-1?"Finish Quiz":"Next Question →";
}
function selectOption(i){selected=i;document.querySelectorAll(".option").forEach((b,n)=>b.classList.toggle("selected",n===i))}
function nextQuestion(){if(selected===null){alert("Please select an answer.");return}if(selected===current[qi][2])score++;qi++;if(qi>=current.length)finishQuiz();else renderQuestion()}
function finishQuiz(){clearInterval(timerInt);document.getElementById("quizProgress").style.width="100%";document.getElementById("question").innerHTML=`🎉 Quiz completed!<br><br>Your score: <strong>${score}/${current.length} (${Math.round(score/current.length*100)}%)</strong><br><br>${score>=4?"Excellent!":"Keep practicing — your skill gap report recommends more practice."}`;document.getElementById("options").innerHTML="";document.getElementById("nextBtn").textContent="Back to Quiz Center";document.getElementById("nextBtn").onclick=closeQuiz}
function closeQuiz(){clearInterval(timerInt);document.getElementById("quizArea").classList.add("hidden");grid.classList.remove("hidden");document.getElementById("nextBtn").onclick=nextQuestion}
function filterJobs(){const q=document.getElementById("search").value.toLowerCase();document.querySelectorAll(".job").forEach(j=>j.style.display=j.dataset.search.includes(q)?"block":"none")}
