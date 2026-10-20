(function(){
  var root=document.documentElement,key='theme';
  try{var s=localStorage.getItem(key);if(s)root.dataset.theme=s}catch(e){}
  var t=document.getElementById('theme');
  if(t)t.onclick=function(){var n=root.dataset.theme==='light'?'dark':'light';root.dataset.theme=n;try{localStorage.setItem(key,n)}catch(e){}};
  var m=document.getElementById('menu'),l=document.getElementById('navlist');
  if(m)m.onclick=function(){var o=l.classList.toggle('open');m.setAttribute('aria-expanded',o)};
  if(l)l.onclick=function(e){if(e.target.tagName==='A')l.classList.remove('open')};
})();
(function(){
  var chips=document.querySelectorAll('.chip');
  chips.forEach(function(c){c.onclick=function(){
    chips.forEach(function(x){x.classList.toggle('on',x===c)});
    document.querySelectorAll('.proj').forEach(function(p){p.hidden=c.dataset.f!=='all'&&p.dataset.cat!==c.dataset.f});
  }});
})();
(function(){
  document.querySelectorAll('.copy').forEach(function(b){b.onclick=function(){
    var t=b.dataset.copy,done=function(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy'},1500)};
    try{navigator.clipboard.writeText(t).then(done,done)}catch(e){done()}
  }});
})();
