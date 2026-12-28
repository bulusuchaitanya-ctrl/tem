// Panchang calculations (shared by page and tests). Needs Astronomy (astronomy-engine).
(function(root){
const A=root.Astronomy||(typeof require!=='undefined'?require('/tmp/ae/package/astronomy.js'):null);
const TITHI=['Pratipada','Dwitiya','Tritiya','Chaturthi','Panchami','Shashthi','Saptami','Ashtami','Navami','Dashami','Ekadashi','Dwadashi','Trayodashi','Chaturdashi','Purnima'];
const NAK=['Ashwini','Bharani','Krittika','Rohini','Mrigashira','Ardra','Punarvasu','Pushya','Ashlesha','Magha','Purva Phalguni','Uttara Phalguni','Hasta','Chitra','Swati','Vishakha','Anuradha','Jyeshtha','Mula','Purva Ashadha','Uttara Ashadha','Shravana','Dhanishta','Shatabhisha','Purva Bhadrapada','Uttara Bhadrapada','Revati'];
const YOGA=['Vishkambha','Priti','Ayushman','Saubhagya','Shobhana','Atiganda','Sukarma','Dhriti','Shula','Ganda','Vriddhi','Dhruva','Vyaghata','Harshana','Vajra','Siddhi','Vyatipata','Variyana','Parigha','Shiva','Siddha','Sadhya','Shubha','Shukla','Brahma','Indra','Vaidhriti'];
const KAR=['Bava','Balava','Kaulava','Taitila','Gara','Vanija','Vishti'];
const RASHI=['Mesha','Vrishabha','Mithuna','Karka','Simha','Kanya','Tula','Vrishchika','Dhanu','Makara','Kumbha','Meena'];
const MONTH=['Chaitra','Vaishakha','Jyeshtha','Ashadha','Shravana','Bhadrapada','Ashwin','Kartika','Margashirsha','Pausha','Magha','Phalguna'];
const WD=['Ravivar','Somvar','Mangalvar','Budhvar','Guruvar','Shukravar','Shanivar'];
const n360=x=>((x%360)+360)%360;
const ayan=d=>23.853+((d-Date.UTC(2000,0,1,12))/31557600000)*0.013964; // Lahiri, approximate
const lon=d=>{const m=A.EclipticGeoMoon(d).lon,s=A.SunPosition(d).elon,a=ayan(d);return{m,s,a,ms:n360(m-a),ss:n360(s-a)}};
const fn={
 tithi:d=>{const L=lon(d);return Math.floor(n360(L.m-L.s)/12)},
 nak:d=>Math.floor(lon(d).ms/(360/27)),
 yoga:d=>{const L=lon(d);return Math.floor(n360(L.ms+L.ss)/(360/27))},
 kar:d=>{const L=lon(d);return Math.floor(n360(L.m-L.s)/6)}
};
const karName=k=>k===0?'Kimstughna':k>=57?['Shakuni','Chatushpada','Naga'][k-57]:KAR[(k-1)%7];
const tithiName=t=>t===29?'Amavasya':TITHI[t%15];
const endOf=(f,d)=>{const v=f(d);let a=+d,b=a,step=36e5;for(let i=0;i<40;i++){b=a+step;if(f(new Date(b))!==v)break;a=b}if(f(new Date(b))===v)return null;while(b-a>3e4){const m=(a+b)/2;if(f(new Date(m))===v)a=m;else b=m}return new Date(b)};
const TZ='America/New_York';
const parts=(d,tz=TZ)=>{const p=new Intl.DateTimeFormat('en-US',{timeZone:tz,year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',second:'numeric',weekday:'short',hourCycle:'h23'}).formatToParts(d);const g=t=>p.find(x=>x.type===t).value;return{y:+g('year'),mo:+g('month'),d:+g('day'),h:+g('hour'),mi:+g('minute'),s:+g('second'),wd:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday'))}};
const midnight=(y,mo,d,tz=TZ)=>{let u=Date.UTC(y,mo-1,d);for(let i=0;i<2;i++){const p=parts(new Date(u),tz);const off=Date.UTC(p.y,p.mo-1,p.d,p.h,p.mi,p.s)-u;u=Date.UTC(y,mo-1,d)-off}return new Date(u)};
function day(y,mo,d,place){
 const obs=new A.Observer(place.lat,place.lon,place.elev||0);const m0=midnight(y,mo,d,place.tz);
 const rise=A.SearchRiseSet(A.Body.Sun,obs,+1,m0,1).date,set=A.SearchRiseSet(A.Body.Sun,obs,-1,m0,1).date;
 const mrise=A.SearchRiseSet(A.Body.Moon,obs,+1,m0,1),mset=A.SearchRiseSet(A.Body.Moon,obs,-1,mrise?mrise.date:m0,1.5);
 const prevSet=A.SearchRiseSet(A.Body.Sun,obs,-1,new Date(+m0-864e5),1).date;
 const wd=parts(m0,place.tz).wd,dl=set-rise,seg=i=>[new Date(+rise+(i-1)*dl/8),new Date(+rise+i*dl/8)],mu=dl/15;
 const t=fn.tithi(rise),k=fn.kar(rise);
 const nm=A.SearchMoonPhase(0,rise,-35).date;const amIdx=(Math.floor(lon(nm).ss/30)+1)%12;
 const kr=t>=15;const puIdx=kr?(amIdx+1)%12:amIdx;
 const L=lon(rise);
 return{date:m0,wd,weekday:WD[wd],rise,set,moonrise:mrise&&mrise.date,moonset:mset&&mset.date,
  tithi:{n:tithiName(t),paksha:t<15?'Shukla':'Krishna',idx:t,end:endOf(fn.tithi,rise)},
  nak:{n:NAK[fn.nak(rise)],end:endOf(fn.nak,rise)},yoga:{n:YOGA[fn.yoga(rise)],end:endOf(fn.yoga,rise)},
  kar:{n:karName(k),end:endOf(fn.kar,rise)},
  moonRashi:RASHI[Math.floor(L.ms/30)],sunRashi:RASHI[Math.floor(L.ss/30)],
  amanta:MONTH[amIdx],purnimanta:MONTH[puIdx],
  samvat:(amIdx>=9&&mo<=4)?y+56:y+57,
  rahu:seg([8,2,7,5,6,4,3][wd]),yama:seg([5,4,3,2,1,7,6][wd]),gulika:seg([7,6,5,4,3,2,1][wd]),
  abhijit:[new Date(+rise+7*mu),new Date(+rise+8*mu)],brahma:[new Date(+rise-2*(rise-prevSet)/15),new Date(+rise-(rise-prevSet)/15)],
  tAt:{set:fn.tithi(set),mid:fn.tithi(new Date(+m0+864e5))}};
}
function vrats(y,mo,d,place,days){
 const out=[];let prev={};
 for(let i=0;i<days;i++){const m0=new Date(+midnight(y,mo,d,place.tz)+i*864e5+43200000);const p=parts(m0,place.tz);const m=midnight(p.y,p.mo,p.d,place.tz);
  const obs=new A.Observer(place.lat,place.lon,0);const rise=A.SearchRiseSet(A.Body.Sun,obs,+1,m,1).date,set=A.SearchRiseSet(A.Body.Sun,obs,-1,m,1).date;
  const tr=fn.tithi(rise),ts=fn.tithi(set),tm=fn.tithi(new Date(+m+864e5));
  const add=(key,name,cond)=>{if(cond&&prev[key]!==i-1){out.push({date:m,name});}if(cond)prev[key]=i};
  add('e','Ekadashi '+(tr<15?'(Shukla)':'(Krishna)'),tr===10||tr===25);
  add('p','Purnima',tr===14);add('a','Amavasya',tr===29);
  add('pr','Pradosh vrat',ts===12||ts===27);add('ms','Masik Shivaratri',tm===28);
  add('sc','Sankashti Chaturthi',tr===18);add('vc','Vinayaka Chaturthi',tr===3);
 }
 return out.sort((a,b)=>a.date-b.date);
}
const api={day,vrats,parts,midnight,TZ};
if(typeof module!=='undefined')module.exports=api;else root.Panchang=api;
})(typeof window!=='undefined'?window:globalThis);
