/* Language switch (EN / VI). Both languages are in the HTML; CSS hides one of them.
   The choice is remembered in localStorage. */
(function(){
  var root=document.documentElement,en=document.getElementById('b-en'),vi=document.getElementById('b-vi');
  function setLang(l,save){
    root.setAttribute('lang',l);
    en.setAttribute('aria-pressed',String(l==='en'));vi.setAttribute('aria-pressed',String(l==='vi'));
    if(save){try{localStorage.setItem('lang',l)}catch(e){}}
  }
  var start='en';
  try{var s=localStorage.getItem('lang');if(s==='vi'||s==='en')start=s;else if((navigator.language||'').toLowerCase().indexOf('vi')===0)start='vi'}catch(e){}
  setLang(start,false);
  en.addEventListener('click',function(){setLang('en',true)});
  vi.addEventListener('click',function(){setLang('vi',true)});
})();
