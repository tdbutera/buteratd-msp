/* ButeraNet Solutions, contact page: writes the assessment request as an email.
   Nothing on this page is sent or stored. The visitor's own email app sends it. */
(function(){
  var f=document.getElementById('request'); if(!f) return;
  var TO='travis@buteranet.com', SUBJECT='Assessment request', LIMIT=1900;
  var status=document.getElementById('request-status'), need=f.elements.failing,
      err=document.getElementById('failing-error'), out=document.getElementById('request-text'),
      outBox=document.getElementById('request-preview');

  function text(){
    return [['What is failing right now','failing'],['Name and organization','who'],
      ['Building type and rough size','building'],['Equipment, servers, accounts or backups involved','equipment'],
      ['Who supports it today','support']].map(function(r){
        var v=f.elements[r[1]].value.trim();
        return v ? r[0]+':\r\n'+v+'\r\n' : '';
      }).filter(Boolean).join('\r\n');
  }
  function say(m){ status.textContent=''; setTimeout(function(){ status.textContent=m; },30); }
  function valid(){
    var ok=need.value.trim()!=='';
    err.hidden=ok;
    if(ok) need.removeAttribute('aria-invalid'); else { need.setAttribute('aria-invalid','true'); need.focus(); }
    return ok;
  }
  function show(){ out.value=text(); outBox.hidden=false; out.focus(); out.select(); }
  function copy(done){
    var t=text();
    if(!navigator.clipboard || !navigator.clipboard.writeText){ show(); say('Your browser blocked the copy. The request is selected below; copy it and email it to '+TO+'.'); return; }
    navigator.clipboard.writeText(t).then(function(){ outBox.hidden=true; say(done); },
      function(){ show(); say('Your browser blocked the copy. The request is selected below; copy it and email it to '+TO+'.'); });
  }
  need.addEventListener('input',function(){ if(need.value.trim()){ err.hidden=true; need.removeAttribute('aria-invalid'); } });
  f.addEventListener('submit',function(e){
    e.preventDefault(); if(!valid()) return;
    var url='mailto:'+TO+'?subject='+encodeURIComponent(SUBJECT)+'&body='+encodeURIComponent(text());
    if(url.length>LIMIT){ copy('That is long enough that some email apps cut it off, so it is copied instead. Paste it into an email to '+TO+'.'); return; }
    window.location.href=url;
    say('Your email app should be open with the request filled in. It is not sent until you press send there. If nothing opened, use Copy the request.');
  });
  document.getElementById('request-copy').addEventListener('click',function(){
    if(valid()) copy('Copied. Paste it into an email to '+TO+'. It is not sent until you send it.');
  });
})();
