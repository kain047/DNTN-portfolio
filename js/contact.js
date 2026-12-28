/* "Copy email" and "Copy number" buttons in the footer. */
(function(){
  var root=document.documentElement;
  document.querySelectorAll('.copy').forEach(function(b){
    b.addEventListener('click',function(){
      var el=document.getElementById(b.getAttribute('data-copy')),txt=el.textContent.trim();
      var done=function(){var old=b.innerHTML;b.textContent=root.getAttribute('lang')==='vi'?'Đã sao chép':'Copied';setTimeout(function(){b.innerHTML=old},1600)};
      var fallback=function(){var r=document.createRange();r.selectNodeContents(el);var sel=window.getSelection();sel.removeAllRanges();sel.addRange(r)};
      if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(done,fallback)}else{fallback()}
    });
  });
})();
