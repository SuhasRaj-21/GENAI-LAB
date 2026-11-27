const landing=document.getElementById("landing"),chatApp=document.getElementById("chatApp");
function openAssistant(){document.body.classList.remove("landing-page");document.body.classList.add("assistant-page");document.getElementById("homePage")?.classList.add("hidden");landing?.classList.add("hidden");chatApp?.classList.add("visible");document.getElementById("chatInput")?.focus();}
document.querySelectorAll("[data-start-chat],#startChat").forEach(button=>button.addEventListener("click",openAssistant));
document.getElementById("newChat")?.addEventListener("click",()=>{openAssistant();clearChat(false)});
const input=document.getElementById("chatInput"),messages=document.getElementById("chatMessages");
function resizeInput(){input.style.height="48px";input.style.height=Math.min(input.scrollHeight,120)+"px";}
input?.addEventListener("input",resizeInput);
function addMessage(role,text){const empty=messages.querySelector(".empty-chat");if(empty)empty.remove();const row=document.createElement("div");row.className=`message-row ${role}`;row.innerHTML=`<div class="message-avatar"><i data-lucide="${role==="user"?"user":"sparkles"}"></i></div><div class="message-bubble">${escapeHtml(text)}</div>`;messages.appendChild(row);refreshIcons();messages.scrollTop=messages.scrollHeight;return row;}
function typingIndicator(){const row=document.createElement("div");row.className="message-row assistant";row.innerHTML='<div class="message-avatar"><i data-lucide="sparkles"></i></div><div class="message-bubble typing"><i></i><i></i><i></i></div>';messages.appendChild(row);refreshIcons();messages.scrollTop=messages.scrollHeight;return row;}
async function sendMessage(text){if(!text.trim())return;addMessage("user",text);input.value="";resizeInput();const typing=typingIndicator();const data=await api("/api/chat",{message:text,language:document.getElementById("chatLanguage").value});typing.remove();if(data.response){addMessage("assistant",data.response);const line=document.getElementById("detectionLine");line.textContent=data.detected?.status==="detected"?`Detected: ${data.detected.name} (${data.detected.code}) • ${Math.round(data.detected.confidence*100)}% confidence`:"Language detection uncertain • manual selection available";}else toast(data.error||"Response unavailable");}
document.getElementById("sendChat")?.addEventListener("click",()=>sendMessage(input.value));
input?.addEventListener("keydown",e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();sendMessage(input.value)}});
document.querySelectorAll("[data-prompt]").forEach(b=>b.addEventListener("click",()=>{sendMessage(b.dataset.prompt)}));
document.getElementById("clearInput")?.addEventListener("click",()=>{input.value="";resizeInput();input.focus()});
async function clearChat(notify=true){await fetch("/api/chat/clear",{method:"POST"});messages.innerHTML='<div class="empty-chat"><div class="assistant-avatar"><i data-lucide="sparkles"></i></div><h3>How can I help you today?</h3><p>Ask in English or any supported Indian language.</p></div>';refreshIcons();if(notify)toast("Conversation cleared");}
document.getElementById("clearChat")?.addEventListener("click",()=>clearChat(true));
