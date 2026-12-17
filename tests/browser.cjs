const {chromium}=require('playwright');const assert=require('node:assert/strict');const {spawn}=require('node:child_process');const fs=require('node:fs/promises');const path=require('node:path');
(async()=>{const port=18765,root=path.resolve(__dirname,'..');const server=spawn('python3',['-m','http.server',String(port),'--bind','127.0.0.1'],{cwd:root,stdio:'ignore'});let browser;
try{
 for(let i=0;i<40;i++){try{if((await fetch(`http://127.0.0.1:${port}`)).ok)break;}catch{}await new Promise(r=>setTimeout(r,100));}
 browser=await chromium.launch({headless:true});const page=await browser.newPage({viewport:{width:1600,height:1000}});const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.route('**/data/config.json',async route=>{const response=await route.fetch();const config=await response.json();config.formActivated=false;await route.fulfill({json:config});});
 const base=`http://127.0.0.1:${port}`;await fs.mkdir(path.join(root,'artifacts'),{recursive:true});
 await page.goto(base);await page.getByRole('heading',{name:/The next question/}).waitFor();await page.screenshot({path:path.join(root,'artifacts/home-desktop.png'),fullPage:true});
 await page.goto(base+'/projects/');assert.equal(await page.locator('[data-project-card]').count(),30);await page.getByRole('searchbox',{name:'Search projects'}).fill('battery');assert.equal(await page.locator('[data-project-card]:visible').count(),1);
 await page.getByRole('searchbox').fill('no-such-project');await page.getByText('No projects match.').waitFor();
 await page.goto(base+'/downloads/');await page.getByRole('button',{name:'Get macOS download'}).click();const dialog=page.getByRole('dialog');await dialog.getByLabel('Name',{exact:true}).fill('Test Researcher');await dialog.getByLabel('Email address',{exact:true}).fill('test@example.com');await dialog.getByLabel(/I am 18/).check();await dialog.getByLabel(/I agree/).check();await dialog.getByRole('button',{name:'Continue to download'}).click();await dialog.getByText(/notifications are being activated/).waitFor();
 await page.getByRole('button',{name:'Close download form'}).click();
 // Network interception isolates tests from the real notification inbox.
 let request=null,downloads=0;
 await page.route('**/data/config.json',async route=>{const response=await route.fetch();const config=await response.json();config.formActivated=true;await route.fulfill({json:config});});
 await page.route('https://formspree.io/f/**',async route=>{request=route.request().postDataJSON();await route.fulfill({json:{ok:true}});});
 await page.route('https://github.com/**/releases/download/**',async route=>{downloads++;await route.fulfill({status:200,headers:{'content-disposition':'attachment; filename="test.dmg"'},body:'test download'});});
 await page.goto(base+'/downloads/');await page.getByRole('button',{name:'Get macOS download'}).click();await dialog.getByLabel('Name',{exact:true}).fill('Test Researcher');await dialog.getByLabel('Email address',{exact:true}).fill('test@example.com');await dialog.getByLabel(/Phone number/).fill('+91 98765 43210');await dialog.getByLabel(/I am 18/).check();await dialog.getByLabel(/I agree/).check();
 await dialog.getByRole('button',{name:'Continue to download'}).click();await page.waitForFunction(()=>document.querySelector('#download-success').dataset.visible==='true');
 assert.equal(request.name,'Test Researcher');assert.equal(request.email,'test@example.com');assert.equal(request.phone,'+919876543210');assert.equal(request.event,'download_requested');assert.equal(request.item_id,'mac');assert.match(request.consent,/accepted/);assert.equal(downloads,1);
 assert.equal(await page.evaluate(()=>localStorage.length),0);assert.equal(await page.evaluate(()=>sessionStorage.length),0);assert.ok(!page.url().includes('test@example.com'));
 await page.goto(base+'/downloads/');await page.getByRole('button',{name:'Get Windows download'}).click();await dialog.getByLabel('Name',{exact:true}).fill('Test Researcher');await dialog.getByLabel('Email address',{exact:true}).fill('test@example.com');await dialog.getByLabel(/I am 18/).check();await dialog.getByLabel(/I agree/).check();
 await page.route('https://formspree.io/f/**',async route=>{await route.fulfill({status:503,json:{ok:false}});});await dialog.getByRole('button',{name:'Continue to download'}).click();await dialog.getByText(/notification could not be confirmed/).waitFor();assert.equal(downloads,1);

 await page.route('https://formspree.io/f/**',async route=>{request=route.request().postDataJSON();await route.fulfill({json:{ok:true}});});
 for (const item of [{path:'/downloads/',button:'Get Windows download',id:'windows'}, {path:'/projects/',button:'Get project ZIP',id:'bell-coherence'}]) {
  await page.goto(base+item.path);await page.getByRole('button',{name:item.button,exact:true}).first().click();
  await dialog.getByLabel('Name',{exact:true}).fill('Test Researcher');await dialog.getByLabel('Email address',{exact:true}).fill('test@example.com');await dialog.getByLabel(/I am 18/).check();await dialog.getByLabel(/I agree/).check();
  await dialog.getByRole('button',{name:'Continue to download'}).click();await page.waitForFunction(()=>document.querySelector('#download-success').dataset.visible==='true');
  assert.equal(request.item_id,item.id);assert.equal(request.phone,'Not provided');
 }
 assert.equal(downloads,3);

 // Production HTTP must not transmit details, even when the provider is activated.
 request=null;
 await page.route('http://download-qualification.test/**',async route=>{await route.fulfill({response:await route.fetch({url:base+new URL(route.request().url()).pathname})});});
 await page.goto('http://download-qualification.test/downloads/');await page.getByRole('button',{name:'Get macOS download'}).click();
 await dialog.getByLabel('Name',{exact:true}).fill('Test Researcher');await dialog.getByLabel('Email address',{exact:true}).fill('test@example.com');await dialog.getByLabel(/I am 18/).check();await dialog.getByLabel(/I agree/).check();
 await dialog.getByRole('button',{name:'Continue to download'}).click();await dialog.getByText(/Please open https/).waitFor();assert.equal(request,null);assert.equal(downloads,3);
 // An embedded form must refuse submission without sending personal information.
 const framePage=await browser.newPage();framePage.on('pageerror',e=>errors.push(e.message));await framePage.route('https://formspree.io/f/**',async route=>{request=route.request().postDataJSON();await route.abort();});await framePage.setContent(`<iframe title="Framed download" src="${base}/downloads/"></iframe>`);
 const framed=framePage.frameLocator('iframe');await framed.getByRole('button',{name:'Get macOS download'}).click();
 await framed.getByLabel('Name',{exact:true}).fill('Test Researcher');await framed.getByLabel('Email address',{exact:true}).fill('test@example.com');await framed.getByLabel(/I am 18/).check();await framed.getByLabel(/I agree/).check();
 await framed.getByRole('button',{name:'Continue to download'}).click();await framed.getByText(/directly in your browser/).waitFor();assert.equal(request,null);assert.equal(downloads,3);await framePage.close();
 await page.setViewportSize({width:390,height:844});await page.goto(base);await page.screenshot({path:path.join(root,'artifacts/home-mobile.png'),fullPage:true});assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
 await page.goto(base+'/projects/');await page.screenshot({path:path.join(root,'artifacts/projects-mobile.png'),fullPage:true});assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
 assert.deepEqual(errors,[]);console.log('PASS desktop/mobile layouts, 30-project search, privacy consent, activation gate, name/phone/email notification, browser download only after acknowledgement, failed submissions, no personal-data browser storage');
}finally{if(browser)await browser.close();server.kill();}})().catch(e=>{console.error(e);process.exitCode=1;});
