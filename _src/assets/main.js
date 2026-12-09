(function(){
  var hdr=document.querySelector('.header');
  function onScroll(){hdr&&hdr.classList.toggle('shadow',window.scrollY>10)}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();

  var burger=document.querySelector('.burger');
  if(burger)burger.addEventListener('click',function(){
    var open=document.body.classList.toggle('open');
    burger.setAttribute('aria-expanded',open);
  });

  // service finder
  var finder=document.getElementById('finder');
  if(finder)finder.addEventListener('submit',function(e){e.preventDefault();location.href=finder.querySelector('select').value;});

  // sectors switcher
  var data=window.SECTORS;
  if(data){
    var card=document.querySelector('.sec-card');
    document.querySelectorAll('.sec-list button').forEach(function(b){
      b.addEventListener('click',function(){
        document.querySelectorAll('.sec-list button').forEach(function(x){x.classList.remove('on')});
        b.classList.add('on');
        var s=data[b.dataset.i];
        card.querySelector('.img').style.backgroundImage='url('+s.img+')';
        card.querySelector('h4').textContent=s.name;
        card.querySelector('ul').innerHTML=s.items.map(function(i){return '<li>'+i+'</li>'}).join('');
        card.querySelector('p').textContent=s.note;
      });
    });
  }

  // reveal
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
  }else{document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in')})}

  // side nav highlight
  var sideLinks=document.querySelectorAll('.side a[href^="#"]');
  if(sideLinks.length&&'IntersectionObserver' in window){
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){sideLinks.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-40% 0px -55% 0px'});
    document.querySelectorAll('.block[id]').forEach(function(b){so.observe(b)});
  }

  // newsletter
  document.querySelectorAll('.news form').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var em=f.querySelector('input').value;
      location.href='mailto:aak@ghana.com?subject='+encodeURIComponent('Please add me to AA&K insights')+'&body='+encodeURIComponent('Please add '+em+' to your client briefing list.');
    });
  });

  // contact form
  var cf=document.getElementById('contactForm');
  if(cf)cf.addEventListener('submit',function(e){
    e.preventDefault();
    var v=function(id){return (document.getElementById(id)||{}).value||''};
    var body='Name: '+v('name')+'\nCompany: '+v('company')+'\nEmail: '+v('email')+'\nPhone: '+v('phone')+'\nService: '+v('service')+'\n\n'+v('msg');
    location.href='mailto:aak@ghana.com?subject='+encodeURIComponent('Website enquiry: '+v('service'))+'&body='+encodeURIComponent(body);
  });
  var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
})();
