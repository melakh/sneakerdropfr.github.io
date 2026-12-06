/* SneakerDropFR : mode nuit commun à toutes les pages (anti-flash + un seul gestionnaire de bascule) */
(function(){
  var KEY='theme-pref';
  function wantDark(){ var s=null; try{ s=localStorage.getItem(KEY); }catch(e){} return s!==null ? s==='dark' : !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches); }
  function apply(d){ document.documentElement.setAttribute('data-theme', d?'dark':'light'); var bs=document.querySelectorAll('#theme-toggle,#theme-toggle-fab,#theme-toggle-footer,#theme-toggle-btn'); for(var i=0;i<bs.length;i++) bs[i].textContent = d?'☀️':'🌙'; }
  apply(wantDark());
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded', function(){ apply(wantDark()); }); else apply(wantDark());
  if(!window.__sdfThemeBound){
    window.__sdfThemeBound=true;
    document.addEventListener('click', function(e){
      var t=e.target && e.target.closest ? e.target.closest('#theme-toggle,#theme-toggle-fab,#theme-toggle-footer,#theme-toggle-btn') : null;
      if(!t) return;
      e.stopPropagation(); e.preventDefault();
      var n=document.documentElement.getAttribute('data-theme')!=='dark';
      apply(n); try{ localStorage.setItem(KEY, n?'dark':'light'); }catch(err){}
    }, true);
  }
})();
