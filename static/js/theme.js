const savedTheme=localStorage.getItem("vaani-theme")||"light";
document.documentElement.dataset.theme=savedTheme;
function refreshIcons(){if(window.lucide)lucide.createIcons();}
function setTheme(theme){document.documentElement.dataset.theme=theme;localStorage.setItem("vaani-theme",theme);const button=document.getElementById("themeToggle");if(button)button.innerHTML=`<i data-lucide="${theme==="dark"?"sun":"moon"}"></i><span>${theme==="dark"?"Light mode":"Dark mode"}</span>`;refreshIcons();}
document.addEventListener("DOMContentLoaded",()=>{setTheme(savedTheme);document.getElementById("themeToggle")?.addEventListener("click",()=>setTheme(document.documentElement.dataset.theme==="dark"?"light":"dark"));document.getElementById("sidebarToggle")?.addEventListener("click",()=>document.getElementById("sidebar").classList.toggle("open"));refreshIcons();});
