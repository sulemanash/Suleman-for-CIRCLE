const burger=document.querySelector('.burger'),menu=document.querySelector('.menu'),drop=menu.querySelector('details');
burger.addEventListener('click',()=>{const open=menu.classList.toggle('open');burger.setAttribute('aria-expanded',open);burger.textContent=open?'Close':'Menu'});
document.addEventListener('click',e=>{if(!drop.contains(e.target))drop.open=false});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&drop.open){drop.open=false;drop.querySelector('summary').focus()}});
// The site has no server: the contact form writes an email in the visitor's own mail app.
const form=document.querySelector('#contact-form');
if(form){
  const topic=new URLSearchParams(location.search).get('topic');
  if(topic&&[...form.topic.options].some(o=>o.value===topic))form.topic.value=topic;
  form.addEventListener('submit',e=>{e.preventDefault();
    const label=form.topic.selectedOptions[0].textContent;
    const body=`${form.message.value}\n\n${form.fullname.value}\n${form.email.value}`;
    location.href=`mailto:info@circlewomen.com?subject=${encodeURIComponent('Website: '+label)}&body=${encodeURIComponent(body)}`;
    document.querySelector('#sent').textContent='Your email app should now be open with this message ready to send. If it did not open, write to info@circlewomen.com.'});
}
