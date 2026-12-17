const config = await fetch(new URL('../data/config.json', import.meta.url),{cache:'no-store'}).then(r=>{if(!r.ok)throw Error('Configuration unavailable');return r.json();});
const projects = await fetch(new URL('../data/projects.json', import.meta.url),{cache:'no-store'}).then(r=>{if(!r.ok)throw Error('Project catalogue unavailable');return r.json();});
const assets = [...config.assets, ...projects.map(p=>({...p,title:p.title,preview:false}))];
const byId = new Map(assets.map(asset=>[asset.id,asset]));
const dialog=document.querySelector('#download-dialog'), form=document.querySelector('#download-form');
let selected=null,busy=false,openedFrom=null;
export function releaseUrl(asset){
 if(config.repository!=='PiraticaX/Q-Studio-Website' || !/^[a-zA-Z0-9._-]+$/.test(config.releaseTag) || !asset || !/^[a-zA-Z0-9._-]+$/.test(asset.filename)) throw Error('Invalid download');
 return `https://github.com/${config.repository}/releases/download/${encodeURIComponent(config.releaseTag)}/${encodeURIComponent(asset.filename)}`;
}
function reset(){form.reset();document.querySelector('#form-result').textContent='';document.querySelector('#form-result').classList.remove('error');document.querySelector('#download-success').dataset.visible='false';form.classList.remove('hidden');}
function openDownload(id,button){
 const asset=byId.get(id);if(!asset)return;selected=asset;openedFrom=button;reset();
 document.querySelector('#download-title').textContent=`Get ${asset.title}`;
 document.querySelector('#download-item').textContent=`${asset.filename} · ${asset.preview?'Unsigned public preview':asset.version||config.version}`;
 document.querySelector('#preview-note').classList.toggle('hidden',!asset.preview);
 dialog.showModal();document.querySelector('#visitor-name').focus();
}
document.addEventListener('click',e=>{
 const button=e.target.closest('[data-download]');if(button){e.preventDefault();openDownload(button.dataset.download,button);}
 if(e.target.closest('[data-close-dialog]') && !busy){dialog.close();openedFrom?.focus();}
});
dialog.addEventListener('cancel',e=>{if(busy)e.preventDefault();});
form.addEventListener('submit',async e=>{
 e.preventDefault();if(busy||!selected)return;
 const result=document.querySelector('#form-result');result.classList.remove('error');result.textContent='';
 if(location.protocol!=='https:' && !['localhost','127.0.0.1','[::1]'].includes(location.hostname)){result.textContent='Please open https://q-studio.qiris.in before submitting your details. Your details have not been sent.';result.classList.add('error');return;}
 if(window.self!==window.top){result.textContent='Open q-studio.qiris.in directly in your browser before submitting your details.';result.classList.add('error');return;}
 const name=form.elements.name.value.trim().replace(/[\r\n]/g,' '), email=form.elements.email.value.trim();
 const phone=form.elements.phone.value.trim().replace(/[\s()-]/g,'');
 if(!name || name.length>100 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length>254){result.textContent='Enter your name and a valid email address.';result.classList.add('error');return;}
 if(phone && !/^\+[1-9]\d{6,14}$/.test(phone)){result.textContent='Use a phone number with a country code, for example +919876543210, or leave it blank.';result.classList.add('error');return;}
 if(!form.elements.adult.checked){result.textContent='This request must be made by an adult using their own details.';result.classList.add('error');return;}
 if(!form.elements.consent.checked){result.textContent='Please read and accept the download privacy notice.';return;}
 if(form.elements.website.value)return;
 if(!config.formActivated){result.textContent='Download notifications are being activated. Please contact info@qiris.in or return shortly. Your details have not been submitted.';result.classList.add('error');return;}
 const endpoint=new URL(config.formEndpoint);
 if(endpoint.origin!=='https://formspree.io' || !/^\/f\/[a-zA-Z0-9]+$/.test(endpoint.pathname)){result.textContent='Download notifications are temporarily unavailable. Please contact info@qiris.in.';result.classList.add('error');return;}
 busy=true;const submit=form.querySelector('[type=submit]');submit.disabled=true;submit.textContent='Recording your request…';
 try{
  const response=await fetch(endpoint,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},credentials:'omit',referrerPolicy:'strict-origin',signal:AbortSignal.timeout(25000),body:JSON.stringify({
   name,email,phone:phone||'Not provided',item:selected.title,item_id:selected.id,filename:selected.filename,version:selected.version||config.version,
   event:'download_requested',requested_at:new Date().toISOString(),notice_version:config.noticeVersion,purpose:'Provide the requested download and keep a download-request record; no marketing consent requested or granted.',
   consent:'Affirmatively accepted download privacy notice',adult_requestor:'Adult requesting with their own details',_subject:`Q-Studio download request — ${selected.title}`,_url:config.canonical+'/downloads/'
  })});
  let data;try{data=await response.json();}catch{throw Error('The download notification could not be confirmed. Please try again.');}
  if(!response.ok || data.ok!==true)throw Error('The download notification could not be confirmed. Please try again or contact info@qiris.in.');
  const url=releaseUrl(selected);form.classList.add('hidden');const success=document.querySelector('#download-success');success.dataset.visible='true';
  const link=document.querySelector('#download-link');link.href=url;link.textContent=`Download ${selected.title}`;
  result.textContent='Your request was accepted. The download is starting. If it does not start, use the button below.';
  // Only clear PII after acknowledgement; never persist it in browser storage or URLs.
  form.reset();window.location.assign(url);
 }catch(error){result.textContent=error.name==='TimeoutError'?'We could not confirm the request in time. Please retry. No download has been started.':error.message;result.classList.add('error');}
 finally{busy=false;submit.disabled=false;submit.textContent='Continue to download';}
});
const search=document.querySelector('#project-search'),category=document.querySelector('#project-category');
if(search&&category){
 const apply=()=>{let count=0;const q=search.value.toLowerCase().trim();for(const card of document.querySelectorAll('[data-project-card]')){const show=(!q||card.dataset.search.includes(q))&&(!category.value||card.dataset.category===category.value);card.hidden=!show;if(show)count++;}document.querySelector('#project-count').textContent=`${count} of ${projects.length} projects`;document.querySelector('#empty-projects').hidden=count>0;};
 search.addEventListener('input',apply);category.addEventListener('change',apply);
}
// No trackers, contact databases, localStorage or analytics calls are used on this site.
