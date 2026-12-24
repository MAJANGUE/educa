const menuBtn=document.getElementById('menuBtn');const mobileMenu=document.getElementById('mobileMenu');const searchBtn=document.getElementById('searchBtn');const searchPanel=document.getElementById('searchPanel');
menuBtn?.addEventListener('click',()=>{const open=mobileMenu.classList.toggle('hidden')===false;menuBtn.setAttribute('aria-expanded',String(open));});
searchBtn?.addEventListener('click',()=>{searchPanel.classList.toggle('hidden');if(!searchPanel.classList.contains('hidden'))document.getElementById('q')?.focus();});
