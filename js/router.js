/* Page switching. One page is visible at a time, chosen by the URL hash (#home, #projects ...).
   To add a page: create pages/<name>.html with <div class="page" id="p-<name>">, add <name> to the list below
   and to PAGES in build.py, and add a link in partials/header.html. */
(function(){
  var names=['home','projects','rb2026','publication','experience','skills','certificates'];
  var nav=document.getElementById('nav'),mb=document.getElementById('menu-btn');
  function route(){
    var h=(location.hash||'').replace('#','');
    if(h==='contact'){
      if(!document.querySelector('.page.on'))document.getElementById('p-home').classList.add('on');
      nav.classList.remove('open');mb.setAttribute('aria-expanded','false');
      document.getElementById('contact').scrollIntoView();return}
    if(names.indexOf(h)<0)h='home';
    names.forEach(function(n){document.getElementById('p-'+n).classList.toggle('on',n===h)});
    nav.querySelectorAll('a.pg').forEach(function(a){
      if(a.getAttribute('href')==='#'+h)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
    });
    nav.classList.remove('open');mb.setAttribute('aria-expanded','false');
    window.scrollTo(0,0);
  }
  window.addEventListener('hashchange',route);route();
  mb.addEventListener('click',function(){var o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',String(o))});
})();
