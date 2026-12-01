const btn=document.querySelector('#checkBtn');
const statusEl=document.querySelector('#status');
btn.addEventListener('click',async()=>{
 const url=document.querySelector('#productUrl').value.trim();
 const api=document.querySelector('#apiUrl').value.trim().replace(/\/$/,'');
 if(!url){statusEl.textContent='Cole primeiro o link do produto.';return;}
 if(!api){statusEl.textContent='Informe o endereço HTTPS da API depois de publicar o backend.';return;}
 btn.disabled=true;statusEl.textContent='Consultando...';
 try{
  const response=await fetch(api+'/v1/products/resolve',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({url})});
  const data=await response.json();
  if(!response.ok) throw new Error(data.detail||'Não foi possível identificar o link.');
  statusEl.textContent='Loja identificada: '+data.store+'. '+data.message;
 }catch(e){statusEl.textContent='Erro: '+e.message;}
 finally{btn.disabled=false;}
});
if('serviceWorker' in navigator){window.addEventListener('load',()=>navigator.serviceWorker.register('./sw.js').catch(()=>{}));}
