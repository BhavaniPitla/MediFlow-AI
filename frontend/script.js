const API = "http://127.0.0.1:8000";
async function register(){
  const fd=new FormData(); fd.append("name",document.getElementById("name").value); fd.append("email",document.getElementById("email").value); fd.append("password",document.getElementById("password").value);
  let r=await fetch(API+"/auth/register",{method:"POST",body:fd}); document.getElementById("msg").innerText=JSON.stringify(await r.json());
}
async function login(){
  const fd=new FormData(); fd.append("email",document.getElementById("email").value); fd.append("password",document.getElementById("password").value);
  let r=await fetch(API+"/auth/login",{method:"POST",body:fd}); let d=await r.json(); localStorage.setItem("token",d.token); if(d.token) location.href="dashboard.html"; else document.getElementById("msg").innerText=d.error;
}
async function uploadDoc(){
  const f=document.getElementById("pdfFile").files[0]; const fd=new FormData(); fd.append("file",f);
  let r=await fetch(API+"/documents/upload",{method:"POST",headers:{Authorization:"Bearer "+localStorage.getItem("token")},body:fd});
  document.getElementById("uploadMsg").innerText=JSON.stringify(await r.json()); loadDocs();
}
async function loadDocs(){
  if(!document.getElementById("docList")) return;
  let r=await fetch(API+"/documents/",{headers:{Authorization:"Bearer "+localStorage.getItem("token")}}); let d=await r.json();
  document.getElementById("docList").innerHTML=(d.documents||[]).map(x=>`<p>${x.filename} - ${x.status}</p>`).join("");
}
async function askChat(){
  const fd=new FormData(); fd.append("question",document.getElementById("chatQ").value);
  let r=await fetch(API+"/chat/",{method:"POST",headers:{Authorization:"Bearer "+localStorage.getItem("token")},body:fd}); let d=await r.json();
  document.getElementById("chatAns").innerText=d.answer;
}
function logout(){ localStorage.removeItem("token"); location.href="login.html"; }
loadDocs();