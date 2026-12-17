const {_electron:electron}=require('playwright');const fs=require('node:fs/promises'),path=require('node:path'),os=require('node:os'),assert=require('node:assert/strict');
(async()=>{assert.ok(process.env.QSTUDIO_TEST_APP,'Supply the qualified Desktop executable');const root=path.resolve(__dirname,'..'),profile=await fs.mkdtemp(path.join(os.tmpdir(),'qstudio-library-'));let app;
try{app=await electron.launch({executablePath:process.env.QSTUDIO_TEST_APP,args:['--user-data-dir='+profile],timeout:180000});const page=await app.firstWindow({timeout:180000});await page.getByRole('heading',{name:'Overview',exact:true}).waitFor({timeout:90000});
 const catalogue=JSON.parse(await fs.readFile(path.join(root,'data/projects.json'),'utf8'));
 for(const entry of catalogue){const archive=(await fs.readFile(path.join(root,'release-assets',entry.filename))).toString('base64');
 const checked=await page.evaluate(async({archive})=>{
  const s=await fetch('/api/v1/auth/session').then(r=>r.json());const headers={'content-type':'application/json','x-csrf-token':s.csrf_token};const call=async(url,body,method='POST')=>{const r=await fetch('/api/v1'+url,{method,headers,body:body?JSON.stringify(body):undefined});const result=await r.json();if(!r.ok)throw new Error(url+' '+JSON.stringify(result));return result;};
  const imported=await call('/projects/import',{workspace_id:s.workspaces[0].id,archive_base64:archive});if(imported.rejected.length)throw new Error(JSON.stringify(imported.rejected));
  const {job}=await call('/projects/'+imported.project_id+'/jobs',{kind:'source',source_path:'src/main.py',shots:256,seed:42,backend:'statevector'});
  let state;for(let i=0;i<120;i++){state=await fetch('/api/v1/jobs/'+job.id).then(r=>r.json());if(['succeeded','failed','timed_out'].includes(state.job.status))break;await new Promise(r=>setTimeout(r,250));}
  if(state.job.status!=='succeeded')throw new Error(JSON.stringify({status:state.job.status,error:state.job.error_message}));
  const result=await fetch('/api/v1/jobs/'+job.id+'/result').then(r=>r.json());
  const reference=await fetch('/api/v1/projects/'+imported.project_id+'/file?path=data%2Fexpected_results.json').then(r=>r.json());const expected=JSON.parse(reference.file.content).variants.main;
  await call('/projects/'+imported.project_id,null,'DELETE');
  return {imported:imported.imported_files,expected,actual:result.result.result};
 },{archive});
 if(checked.expected.probabilities){for(const [bits,p] of Object.entries(checked.expected.probabilities))assert.ok(Math.abs(p-(checked.actual.probabilities[bits]||0))<1e-10,entry.id+': '+bits);}else assert.deepEqual(checked.actual.counts,checked.expected.reference_counts_256_shots_seed_42);
 console.log('PASS import and real source run',entry.id,checked.imported,'files');
 }
 console.log('PASS all 30 archives imported and executed in the actual Desktop package');
}finally{if(app)await app.close();await fs.rm(profile,{recursive:true,force:true});}})().catch(e=>{console.error(e);process.exitCode=1;});
