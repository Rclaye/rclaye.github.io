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
(function(){
  // Silent evidence clips: play only while on screen; respect reduced motion.
  var vids=document.querySelectorAll('video.clip-video');
  if(!vids.length)return;
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  vids.forEach(function(v){
    v.muted=true;
    if(reduce){v.controls=true;return}
    v.addEventListener('click',function(){v.paused?v.play():v.pause()});
  });
  if(reduce||!('IntersectionObserver' in window))return;
  var io=new IntersectionObserver(function(es){es.forEach(function(e){
    var v=e.target;
    if(e.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause();
  })},{threshold:.5});
  vids.forEach(function(v){io.observe(v)});
})();
