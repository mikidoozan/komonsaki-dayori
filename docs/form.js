(function(){
  var f=document.getElementById('wl'), m=document.getElementById('msg');
  if(!f) return;
  f.addEventListener('submit',function(ev){
    ev.preventDefault();
    var c=window.KD_CONFIG||{}, d=new FormData(f);
    if(d.get('website')) return; // honeypot
    if(!f.checkValidity()){f.reportValidity();return;}
    function show(cls,t){m.className=cls;m.textContent=t;}
    if(c.endpoint){
      fetch(c.endpoint,{method:'POST',body:d,headers:{'Accept':'application/json'}})
        .then(function(r){ if(r.ok){f.reset();show('ok','ご登録ありがとうございます。サービス開始の準備が整い次第、メールでご案内します。');} else {show('info','送信に失敗しました。お手数ですが、時間をおいてもう一度お試しください。');}})
        .catch(function(){show('info','送信に失敗しました。通信環境をご確認のうえ、もう一度お試しください。');});
    } else if(c.mailto){
      var body='事務所名: '+(d.get('office')||'')+'\nメール: '+d.get('email')+'\n顧問先数: '+(d.get('clients')||'')+'\nご要望: '+(d.get('note')||'');
      location.href='mailto:'+c.mailto+'?subject='+encodeURIComponent('【顧問先だより】先行登録')+'&body='+encodeURIComponent(body);
      show('ok','メールソフトが開きます。そのまま送信すると登録が完了します。');
    } else {
      show('info','ただいま先行登録の受付準備中です。公開までもうしばらくお待ちください(入力内容は送信・保存されていません)。');
    }
  });
})();
