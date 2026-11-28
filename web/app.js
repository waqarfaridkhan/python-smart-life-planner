const DEST=[
  {
    "name": "Murree",
    "region": "Punjab",
    "category": "Mountains",
    "transport": 2500,
    "room": 4500,
    "food": 1500,
    "activities": 1000,
    "misc": 500,
    "capacity": 2,
    "travel_categories": [
      "Budget",
      "Standard",
      "Premium"
    ],
    "transport_options": [
      "Bus",
      "Car",
      "Flight"
    ],
    "accommodation_options": [
      "Guesthouse",
      "Hotel",
      "Resort"
    ]
  },
  {
    "name": "Nathiagali",
    "region": "Khyber Pakhtunkhwa",
    "category": "Mountains",
    "transport": 3500,
    "room": 5000,
    "food": 1600,
    "activities": 1000,
    "misc": 500,
    "capacity": 2,
    "travel_categories": [
      "Budget",
      "Standard",
      "Premium"
    ],
    "transport_options": [
      "Bus",
      "Car",
      "Flight"
    ],
    "accommodation_options": [
      "Guesthouse",
      "Hotel",
      "Resort"
    ]
  },
  {
    "name": "Swat",
    "region": "Khyber Pakhtunkhwa",
    "category": "Mountains",
    "transport": 5000,
    "room": 5000,
    "food": 1500,
    "activities": 1200,
    "misc": 500,
    "capacity": 2,
    "travel_categories": [
      "Budget",
      "Standard",
      "Premium"
    ],
    "transport_options": [
      "Bus",
      "Car",
      "Flight"
    ],
    "accommodation_options": [
      "Guesthouse",
      "Hotel",
      "Resort"
    ]
  },
  {
    "name": "Kalam",
    "region": "Khyber Pakhtunkhwa",
    "category": "Mountains",
    "transport": 6500,
    "room": 5500,
    "food": 1600,
    "activities": 1500,
    "misc": 500,
    "capacity": 2,
    "travel_categories": [
      "Budget",
      "Standard",
      "Premium"
    ],
    "transport_options": [
      "Bus",
      "Car",
      "Flight"
    ],
    "accommodation_options": [
      "Guesthouse",
      "Hotel",
      "Resort"
    ]
  },
  {
    "name": "Hunza",
    "region": "Gilgit-Baltistan",
    "category": "Mountains",
    "transport": 10000,
    "room": 6500,
    "food": 2000,
    "activities": 2000,
    "misc": 500,
    "capacity": 2,
    "travel_categories": [
      "Budget",
      "Standard",
      "Premium"
    ],
    "transport_options": [
      "Bus",
      "Car",
      "Flight"
    ],
    "accommodation_options": [
      "Guesthouse",
      "Hotel",
      "Resort"
    ]
  },
  {
    "name": "Skardu",
    "region": "Gilgit-Baltistan",
    "category": "Lakes & Nature",
    "transport": 12000,
    "room": 7000,
    "food": 2000,
    "activities": 2500,
    "misc": 500,
    "capacity": 2,
    "travel_categories": [
      "Budget",
      "Standard",
      "Premium"
    ],
    "transport_options": [
      "Bus",
      "Car",
      "Flight"
    ],
    "accommodation_options": [
      "Guesthouse",
      "Hotel",
      "Resort"
    ]
  },
  {
    "name": "Naran",
    "region": "Khyber Pakhtunkhwa",
    "category": "Lakes & Nature",
    "transport": 7000,
    "room": 6000,
    "food": 1800,
    "activities": 1500,
    "misc": 500,
    "capacity": 2,
    "travel_categories": [
      "Budget",
      "Standard",
      "Premium"
    ],
    "transport_options": [
      "Bus",
      "Car",
      "Flight"
    ],
    "accommodation_options": [
      "Guesthouse",
      "Hotel",
      "Resort"
    ]
  },
  {
    "name": "Lahore",
    "region": "Punjab",
    "category": "Historical Places",
    "transport": 2500,
    "room": 4000,
    "food": 1400,
    "activities": 1000,
    "misc": 500,
    "capacity": 2,
    "travel_categories": [
      "Budget",
      "Standard",
      "Premium"
    ],
    "transport_options": [
      "Bus",
      "Car",
      "Flight"
    ],
    "accommodation_options": [
      "Guesthouse",
      "Hotel",
      "Resort"
    ]
  },
  {
    "name": "Islamabad",
    "region": "Islamabad Capital Territory",
    "category": "Historical Places",
    "transport": 3000,
    "room": 5000,
    "food": 1500,
    "activities": 1000,
    "misc": 500,
    "capacity": 2,
    "travel_categories": [
      "Budget",
      "Standard",
      "Premium"
    ],
    "transport_options": [
      "Bus",
      "Car",
      "Flight"
    ],
    "accommodation_options": [
      "Guesthouse",
      "Hotel",
      "Resort"
    ]
  }
]
;
const $=id=>document.getElementById(id), esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])), clone=x=>JSON.parse(JSON.stringify(x)), round=x=>Math.round((x+Number.EPSILON)*100)/100, money=x=>'Rs. '+Number(x).toLocaleString('en-PK',{minimumFractionDigits:2,maximumFractionDigits:2});
const DEFAULT_DEVELOPER={"developer_name": "Waqar Farid", "github_username": "Waqarfaridkhan", "email": "waqarfaridkhan01@gmail.com"}; const KEY='smart-life-planner-v1'; let db={trips:[],budgets:[],developer:{...DEFAULT_DEVELOPER}};try{let raw=JSON.parse(localStorage.getItem(KEY));if(raw&&Array.isArray(raw.trips)&&Array.isArray(raw.budgets)&&raw.developer)db=raw}catch(e){}; db.developer={...DEFAULT_DEVELOPER}; try{localStorage.setItem(KEY,JSON.stringify(db))}catch(e){};let draft=null,budget=null,editId=null,previousTrip=null,previousBudget=null;
function developerFooter(){ $('developerFooter').textContent=`Developed by ${db.developer.developer_name} · GitHub: ${db.developer.github_username} · ${db.developer.email}`; } function save(){localStorage.setItem(KEY,JSON.stringify(db));overview();developerFooter()}function msg(s,bad=false){$('message').innerHTML='<p class="notice '+(bad?'bad':'')+'">'+esc(s)+'</p>'}function guard(fn){return (...a)=>{try{fn(...a)}catch(e){msg(e.message,true)}}}function go(id){document.querySelectorAll('main section').forEach(e=>e.classList.toggle('hidden',e.id!==id));document.querySelectorAll('nav button').forEach(e=>e.classList.toggle('active',e.dataset.page===id));$('message').innerHTML='';if(id==='records')records();if(id==='home')overview()}document.querySelectorAll('[data-page],[data-go]').forEach(e=>e.onclick=()=>go(e.dataset.page||e.dataset.go));
function metric(k,v){return `<div class="metric">${esc(k)}<strong>${esc(v)}</strong></div>`}function overview(){$('overview').innerHTML=metric('Confirmed trips',db.trips.length)+metric('Monthly reports',db.budgets.length)+metric('Destinations',DEST.length)}function options(a){return a.map(v=>`<option>${esc(v)}</option>`).join('')}function table(headers,rows){return `<table><thead><tr>${headers.map(x=>`<th>${esc(x)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(x=>`<td>${x}</td>`).join('')}</tr>`).join('')}</tbody></table>`}function formData(f){return Object.fromEntries(new FormData(f))}function validNum(x,min,max=Infinity,integer=false){if(String(x).trim()===''||!Number.isFinite(+x)||+x<min||+x>max||(integer&&!Number.isInteger(+x)))throw Error('Invalid numeric input. Check the allowed range.');return +x}
const fields=[['budget','Budget (PKR)','number',100000,.01],['travellers','Travellers','number',4,1,50],['destination','Destination',DEST.map(d=>d.name)],['departure','Departure city','text','Lahore'],['days','Days','number',3,1,30],['nights','Nights','number',2,0,30],['category','Travel category',['Budget','Standard','Premium']],['transport','Transport',['Bus','Car','Flight']],['accommodation','Accommodation',['Guesthouse','Hotel','Resort']],['preference','Destination preference',['Any','Mountains','Historical Places','Lakes & Nature']]];
$('tripFields').innerHTML=fields.map(([k,l,t,v,min,max])=>`<label>${l}${Array.isArray(t)?`<select name="${k}">${options(t)}</select>`:`<input required name="${k}" type="${t}" value="${v}" ${min!==undefined?`min="${min}"`:''} ${max!==undefined?`max="${max}"`:''} ${k==='budget'?'step="0.01"':''}>`}</label>`).join('');
function calc(t){let d=DEST.find(d=>d.name===t.destination);if(!d)throw Error('Unknown destination');let n=validNum(t.travellers,1,50,true),days=validNum(t.days,1,30,true),nights=validNum(t.nights,0,days,true),b=validNum(t.budget,.01),f={Budget:.8,Standard:1,Premium:1.5}[t.category],tr={Bus:1,Car:1.5,Flight:3}[t.transport],ac={Guesthouse:.7,Hotel:1,Resort:2}[t.accommodation];if(!t.departure.trim()||!f||!tr||!ac||!d.travel_categories.includes(t.category)||!d.transport_options.includes(t.transport)||!d.accommodation_options.includes(t.accommodation))throw Error('Invalid trip preference');let rooms=Math.ceil(n/d.capacity),c={Transportation:round(d.transport*n*tr*f*(t.departure.trim().toLowerCase()===d.name.toLowerCase()?.5:1)),Accommodation:round(d.room*rooms*nights*ac*f),Food:round(d.food*n*days*f),Activities:round(d.activities*n*days*f),Miscellaneous:round(d.misc*n*days*f)};c.Emergency=round(Object.values(c).reduce((a,b)=>a+b,0)*.1);let total=round(Object.values(c).reduce((a,b)=>a+b,0)),balance=round(b-total);return {c,total,balance,rooms,per:round(total/n),status:balance===0?'Exactly Within Budget':balance>0?'Within Budget':'Over Budget'}}
function itinerary(t){return Array.from({length:+t.days},(_,i)=>`Day ${i+1}: ${i===0?'Depart '+t.departure+' for '+t.destination+'. ':''}Explore ${t.destination} and local activities. ${i<+t.nights?'Overnight at '+t.accommodation+'. ':''}${i===+t.days-1?(+t.nights===+t.days?'Return next morning to ':'Return to ')+t.departure+'.':''}`)}function tripHTML(t){let c=calc(t);return `<div class="metrics">${metric('Total estimate',money(c.total))}${metric(c.balance<0?'Shortage':'Remaining',money(Math.abs(c.balance)))}</div><p class="${c.balance<0?'bad':'good'}"><b>${c.status}</b> · ${c.rooms} room(s) · ${money(c.per)} per person</p>`+table(['Expense','PKR'],Object.entries(c.c).map(([k,v])=>[esc(k),money(v)]))+`<h3 style="margin-top:18px">Day-wise itinerary</h3><ol>${itinerary(t).map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`}function setTrip(t){draft=clone(t);for(let [k,v] of Object.entries(t))if($('tripForm').elements[k])$('tripForm').elements[k].value=v;$('tripResult').innerHTML=tripHTML(t);$('alternatives').innerHTML=''}$('tripForm').onsubmit=guard(e=>{e.preventDefault();let t=formData(e.target);calc(t);setTrip(t);msg('Draft calculated. Confirm to save.')});$('tripForm').oninput=()=>{draft=null;$('tripResult').textContent='Inputs changed. Calculate again before confirming.';$('alternatives').innerHTML=''};$('cancelTrip').onclick=()=>{if(previousTrip)setTrip(previousTrip);else{draft=null;$('tripResult').textContent='Draft cancelled.';$('alternatives').innerHTML=''}msg('Unsaved changes discarded.')};
$('optimize').onclick=guard(()=>{if(!draft)throw Error('Calculate a trip first.');let t=draft,c=calc(t),arr=[],seen=new Set();function add(reason,patch){let v={...t,...patch},key=JSON.stringify(v);if(key===JSON.stringify(t)||seen.has(key))return;seen.add(key);try{let z=calc(v);if(z.balance>=0)arr.push({reason,v,z})}catch(e){}}for(let n=+t.travellers-1;n>=1;n--)add('Reduce travellers',{travellers:String(n)});for(let d=1;d<=+t.days;d++)for(let n=0;n<=Math.min(d,+t.nights);n++)add('Reduce duration',{days:String(d),nights:String(n)});DEST.forEach(d=>add('Change destination',{destination:d.name}));for(let category of ['Budget','Standard','Premium'])for(let transport of ['Bus','Car','Flight'])for(let accommodation of ['Guesthouse','Hotel','Resort'])add('Adjust preferences',{category,transport,accommodation});let pref=x=>t.preference==='Any'||DEST.find(d=>d.name===x.v.destination).category===t.preference;arr.sort((a,b)=>Number(pref(b))-Number(pref(a))||b.v.travellers-a.v.travellers||b.v.days-a.v.days||b.v.nights-a.v.nights||b.z.balance-a.z.balance);let max=Math.max(c.balance>=0?+t.travellers:0,...arr.filter(a=>a.reason==='Reduce travellers').map(a=>+a.v.travellers));$('alternatives').innerHTML=`<div class="panel"><h3>Affordable alternatives</h3><p>Minimum budget for original plan: ${money(c.total)} · Additional budget: ${money(Math.max(0,-c.balance))} · Maximum travellers with original preferences: ${max}</p><p>${arr.length} feasible single-strategy alternatives. Showing up to 100.</p><div class="scroll">${table(['Strategy','Plan','Total / action'],arr.slice(0,100).map((a,i)=>[esc(a.reason),esc(`${a.v.destination} · ${a.v.travellers} people · ${a.v.days}D/${a.v.nights}N · ${a.v.category}/${a.v.transport}/${a.v.accommodation}`),money(a.z.total)+` <button data-alt="${i}">Use</button>`]))}</div></div>`;$('alternatives').querySelectorAll('[data-alt]').forEach(e=>e.onclick=()=>setTrip(arr[+e.dataset.alt].v))});
const cats={'Home & Kitchen':['Grocery','Electricity','Gas','Water','Internet','Rent','Kitchen supplies','Medical expenses','Transportation','Emergency savings','Other expenses'],'Personal Finance':['Cosmetics and personal care','Fitness and gym','Health and medical','Shopping','Clothing','Food and restaurants','Transportation','Education','Entertainment','Investments and savings','Other expenses']};const uid=()=>globalThis.crypto?.randomUUID?.()||Date.now().toString(36)+'-'+Math.random().toString(36).slice(2);function developerOK(){let d=db.developer;if(!d.developer_name?.trim()||!d.github_username?.trim()||!/^\S+@\S+\.\S+$/.test(d.email||''))throw Error('Invalid developer configuration.')}function confirmRecord(type,value){developerOK();if(!confirm('Confirm and save this report?'))return;let r={id:uid(),date:new Date().toISOString(),value:clone(value),developer:clone(db.developer)};db[type].push(r);save();if(type==='trips')previousTrip=clone(value);else previousBudget=clone(value);msg('Confirmed report saved. Open Saved reports to print or export.')} $('confirmTrip').onclick=guard(()=>{if(!draft)throw Error('Calculate a trip first.');confirmRecord('trips',draft)});
$('budgetForm').elements.month.value=new Date().toISOString().slice(0,7);$('budgetForm').onsubmit=guard(e=>{e.preventDefault();let f=formData(e.target);if(budget&&!confirm('Replace the current budget draft?'))return;budget={amount:validNum(f.amount,.01),month:f.month,type:f.type,planned:cats[f.type].map(name=>({name,amount:0})),expenses:[]};editId=null;renderBudget()});function summary(b){let rows=b.planned.map(p=>{let actual=round(b.expenses.filter(e=>e.category===p.name).reduce((a,e)=>a+e.amount,0));return {...p,actual,difference:round(p.amount-actual)}}),planned=round(rows.reduce((a,p)=>a+p.amount,0)),actual=round(rows.reduce((a,p)=>a+p.actual,0)),balance=round(b.amount-actual),savings=Math.max(0,balance);return{rows,planned,actual,balance,savings,percent:round(savings/b.amount*100),unallocated:round(b.amount-planned)}}function budgetHTML(b){let s=summary(b);return `<div class="metrics">${metric('Available',money(b.amount))}${metric('Planned',money(s.planned))}${metric('Actual',money(s.actual))}${metric('Balance',money(s.balance))}${metric('Savings',money(s.savings))}${metric('Savings rate',s.percent+'%')}${metric('Unallocated',money(s.unallocated))}${metric('Overall overspend',money(Math.max(0,-s.balance)))}</div><p>Overspending categories: ${esc(s.rows.filter(r=>r.difference<0).map(r=>r.name).join(', ')||'None')}</p>`}function renderBudget(){ $('budgetWork').classList.toggle('hidden',!budget);if(!budget)return;let s=summary(budget);$('budgetSummary').innerHTML=budgetHTML(budget);$('categories').innerHTML=table(['Category','Planned','Actual','Action'],s.rows.map((p,i)=>[esc(p.name),`<input aria-label="Planned amount" type="number" min="0" step=".01" value="${p.amount}" data-plan="${i}">`,money(p.actual),`<button class="secondary" data-delcat="${i}">Remove</button>`]));$('categories').querySelectorAll('[data-plan]').forEach(e=>e.onchange=guard(()=>{budget.planned[+e.dataset.plan].amount=validNum(e.value,0);renderBudget()}));$('categories').querySelectorAll('[data-delcat]').forEach(e=>e.onclick=guard(()=>{let p=budget.planned[+e.dataset.delcat];if(budget.expenses.some(x=>x.category===p.name))throw Error('Remove associated expenses first.');budget.planned.splice(+e.dataset.delcat,1);renderBudget()}));$('expenseForm').elements.category.innerHTML=options(budget.planned.map(p=>p.name));$('expenseForm').elements.date.value=budget.month+'-01';$('expenses').innerHTML=table(['Date / description','Amount','Action'],budget.expenses.map((e,i)=>[esc(e.date+' · '+e.category+' · '+e.description),money(e.amount),`<button class="secondary" data-edit="${i}">Edit</button> <button class="secondary" data-delete="${i}">Delete</button>`]));$('expenses').querySelectorAll('[data-edit]').forEach(x=>x.onclick=()=>{let e=budget.expenses[+x.dataset.edit];editId=e.id;for(let k of ['category','amount','description','date'])$('expenseForm').elements[k].value=e[k]});$('expenses').querySelectorAll('[data-delete]').forEach(x=>x.onclick=()=>{if(confirm('Delete expense?')){budget.expenses.splice(+x.dataset.delete,1);editId=null;renderBudget()}})}$('categoryForm').onsubmit=guard(e=>{e.preventDefault();let f=formData(e.target),name=f.name.trim();if(!name||budget.planned.some(p=>p.name.toLowerCase()===name.toLowerCase()))throw Error('Empty or duplicate category.');budget.planned.push({name,amount:validNum(f.amount,0)});e.target.reset();renderBudget()});$('expenseForm').onsubmit=guard(e=>{e.preventDefault();let f=formData(e.target);if(!f.description.trim()||!f.date.startsWith(budget.month+'-')||!budget.planned.some(p=>p.name===f.category))throw Error('Enter a description, valid category and date within the budget month.');let item={...f,amount:validNum(f.amount,0),id:editId||uid()};if(editId){let i=budget.expenses.findIndex(x=>x.id===editId);if(i<0)throw Error('Expense not found');budget.expenses[i]=item}else budget.expenses.push(item);editId=null;e.target.reset();renderBudget()});$('cancelExpense').onclick=()=>{editId=null;$('expenseForm').reset();renderBudget()};$('confirmBudget').onclick=guard(()=>{if(!budget)throw Error('Create a budget first');confirmRecord('budgets',budget)});$('cancelBudget').onclick=()=>{budget=previousBudget?clone(previousBudget):null;editId=null;renderBudget();msg('Unsaved budget changes discarded.')};
function records(){let all=[...db.trips.map(r=>({...r,type:'trips'})),...db.budgets.map(r=>({...r,type:'budgets'}))];$('recordsList').innerHTML=all.length?table(['Report','Date','Action'],all.map((r,i)=>[esc(r.type==='trips'?r.value.destination+' trip':r.value.month+' budget'),esc(r.date.slice(0,10)),`<button data-print="${i}">Print / PDF</button> <button class="secondary" data-load="${i}">Load</button>`])):'No confirmed reports yet.';$('recordsList').querySelectorAll('[data-print]').forEach(e=>e.onclick=()=>printReport(all[+e.dataset.print]));$('recordsList').querySelectorAll('[data-load]').forEach(e=>e.onclick=()=>{let r=all[+e.dataset.load];if(r.type==='trips'){previousTrip=clone(r.value);setTrip(r.value);go('trip')}else{previousBudget=clone(r.value);budget=clone(r.value);renderBudget();go('budget')}})}function printReport(r){let t=r.value,d=r.developer;let body=r.type==='trips'?`<p>${esc(t.departure)} → ${esc(t.destination)} · ${esc(t.travellers)} travellers · ${esc(t.days)} days / ${esc(t.nights)} nights</p><p>${esc(t.category)} / ${esc(t.transport)} / ${esc(t.accommodation)} · Available: ${money(t.budget)}</p>`+tripHTML(t):`<p>${esc(t.month)} · ${esc(t.type)}</p>`+budgetHTML(t)+table(['Category','Planned','Actual','Difference'],summary(t).rows.map(p=>[esc(p.name),money(p.amount),money(p.actual),money(p.difference)]));$('printArea').innerHTML=`<h1>Smart Life Planner</h1><h2>${r.type==='trips'?'Pakistan Trip Plan':'Monthly Financial Report'}</h2><p>Report ID: ${esc(r.id)} · Generated: ${esc(r.date)}</p>${body}<footer>${esc(d.developer_name)} · GitHub: ${esc(d.github_username)} · ${esc(d.email)}</footer>`;window.print()}
$('exportData').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(db,null,2)],{type:'application/json'}));a.download='smart-life-planner-backup.json';a.click();URL.revokeObjectURL(a.href)};$('importData').onchange=async e=>{try{let x=JSON.parse(await e.target.files[0].text());if(!Array.isArray(x.trips)||!Array.isArray(x.budgets)||!x.developer||typeof x.developer!=='object')throw Error('Invalid backup');for(let r of x.trips){if(!r.id||!r.date||!r.developer)throw Error('Invalid trip record');calc(r.value)}for(let r of x.budgets){if(!r.id||!r.date||!r.developer||!Array.isArray(r.value.planned)||!Array.isArray(r.value.expenses))throw Error('Invalid budget record');validNum(r.value.amount,.01);summary(r.value)}if(confirm('Replace all local records with this backup?')){db=x;db.developer={...DEFAULT_DEVELOPER};save();records();msg('Backup imported.')}}catch(err){msg(err.message,true)}};overview();developerFooter();
