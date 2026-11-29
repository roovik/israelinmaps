# Executed by tools/hebrew.py after alphabet.py (shares globals). Builds /hebrew/numbers/ as an installable web app.
NJS = r"""<script>
(function(){
var $=function(i){return document.getElementById(i)};function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
var say=function(t){if(window.heSay)heSay(t)};
function ic(){return '<svg class="ic" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M7 4.5v15l12-7.5z"/></svg>'}
// feminine (counting) and masculine forms: [spoken with vowels, plain, transliteration]
var FEM=[['אֶפֶס','אפס','efes'],['אַחַת','אחת','achat'],['שְׁתַּיִם','שתיים','shtayim'],['שָׁלוֹשׁ','שלוש','shalosh'],['אַרְבַּע','ארבע','arba'],['חָמֵשׁ','חמש','chamesh'],['שֵׁשׁ','שש','shesh'],['שֶׁבַע','שבע','sheva'],['שְׁמוֹנֶה','שמונה','shmone'],['תֵּשַׁע','תשע','tesha'],['עֶשֶׂר','עשר','eser']];
var MAS=[null,['אֶחָד','אחד','echad'],['שְׁנַיִם','שניים','shnayim'],['שְׁלוֹשָׁה','שלושה','shlosha'],['אַרְבָּעָה','ארבעה','arba’a'],['חֲמִשָּׁה','חמישה','chamisha'],['שִׁשָּׁה','שישה','shisha'],['שִׁבְעָה','שבעה','shiv’a'],['שְׁמוֹנָה','שמונה','shmona'],['תִּשְׁעָה','תשעה','tish’a'],['עֲשָׂרָה','עשרה','asara']];
var TEEN=[null,['אַחַת עֶשְׂרֵה','achat esre'],['שְׁתֵּים עֶשְׂרֵה','shteim esre'],['שְׁלוֹשׁ עֶשְׂרֵה','shlosh esre'],['אַרְבַּע עֶשְׂרֵה','arba esre'],['חֲמֵשׁ עֶשְׂרֵה','chamesh esre'],['שֵׁשׁ עֶשְׂרֵה','shesh esre'],['שְׁבַע עֶשְׂרֵה','shva esre'],['שְׁמוֹנֶה עֶשְׂרֵה','shmone esre'],['תְּשַׁע עֶשְׂרֵה','tsha esre']];
var TENS={2:['עֶשְׂרִים','esrim'],3:['שְׁלוֹשִׁים','shloshim'],4:['אַרְבָּעִים','arbaim'],5:['חֲמִשִּׁים','chamishim'],6:['שִׁשִּׁים','shishim'],7:['שִׁבְעִים','shivim'],8:['שְׁמוֹנִים','shmonim'],9:['תִּשְׁעִים','tishim']};
var MT=[null,['אַחַד עָשָׂר','achad asar'],['שְׁנֵים עָשָׂר','shneim asar'],['שְׁלוֹשָׁה עָשָׂר','shlosha asar'],['אַרְבָּעָה עָשָׂר','arba’a asar'],['חֲמִשָּׁה עָשָׂר','chamisha asar'],['שִׁשָּׁה עָשָׂר','shisha asar'],['שִׁבְעָה עָשָׂר','shiva asar'],['שְׁמוֹנָה עָשָׂר','shmona asar'],['תִּשְׁעָה עָשָׂר','tisha asar']];
function cj(w){return w.indexOf('שְׁ')==0?['וּ','u-']:['וְ','ve-']}
var HUN={1:['מֵאָה','mea'],2:['מָאתַיִם','matayim']};
function f(n){return FEM[n]}
// number 0..999 -> [spoken, translit]
function nw(n,g){var m=g=='m';
 if(n<=10)return m&&n>0?[MAS[n][0],MAS[n][2]]:[FEM[n][0],FEM[n][2]];
 if(n<20){var t=m?MT[n-10]:TEEN[n-10];return [t[0],t[1]]}
 if(n<100){var t=Math.floor(n/10),u=n%10;if(!u)return TENS[t].slice();var U=m?MAS[u]:FEM[u],c=cj(U[0]);return [TENS[t][0]+' '+c[0]+U[0],TENS[t][1]+' '+c[1]+U[2]]}
 if(n<1000){var h=Math.floor(n/100),r=n%100,hw=h<3?HUN[h]:[FEM[h][0]+' מֵאוֹת',FEM[h][2]+' meot'];if(!r)return hw.slice();var rw=nw(r,g),c2=cj(rw[0]);return [hw[0]+' '+c2[0]+rw[0],hw[1]+' '+c2[1]+rw[1]]}
 return ['אֶלֶף','elef']}
function gp(list){var h='<div class="nhd"><span>Female form</span><span>Male form</span></div><div class="ncount">';list.forEach(function(i){var a=nw(i,'f'),b=nw(i,'m');h+='<div class="nc2"><span class="nn">'+i+'</span>'+half(a[0].replace(/[֑-ׇ]/g,''),a[1],a[0])+half(b[0].replace(/[֑-ׇ]/g,''),b[1],b[0])+'</div>'});return h+'</div>'}
var tab='c';
function tabs(){var T=[['c','Count'],['t','Tens'],['b','Big'],['m','Money'],['k','Clock'],['q','Quiz']];$('ntabs').innerHTML=T.map(function(x){return '<button class="ct'+(x[0]==tab?' on':'')+'" data-t="'+x[0]+'">'+x[1]+'</button>'}).join('');
 document.querySelectorAll('.ct').forEach(function(b){b.onclick=function(){tab=b.getAttribute('data-t');draw()}})}
function cap(t){return t.charAt(0).toUpperCase()+t.slice(1)}
function wb(he,tr){return '<span class="ww"><span class="wh" lang="he" dir="rtl">'+he+'</span><span class="wt">'+esc(tr)+'</span></span><span class="wp">'+ic()+'</span>'}
function row(num,he,tr,sp){var i=tr.indexOf(' ('),en='';if(i>=0){en=cap(tr.slice(i+2).replace(/\)$/,''));tr=tr.slice(0,i)}return '<button class="wr" data-s="'+esc(sp)+'"><span class="wl">'+(num?'<b class="wn">'+num+'</b>':'')+(en?'<span class="we">'+esc(en)+'</span>':'')+'</span>'+wb(he,tr)+'</button>'}
function half(he,tr,sp){return '<button class="wr wc" data-s="'+esc(sp)+'">'+wb(he,tr)+'</button>'}
function bind(){document.querySelectorAll('[data-s]').forEach(function(b){b.onclick=function(){say(b.getAttribute('data-s'))}})}
function count(){var h='<h2>Counting 0 to 10</h2><div class="nhd"><span>Female form</span><span>Male form</span></div><div class="ncount one">';
 for(var i=0;i<=10;i++){var m=MAS[i];var q=m||FEM[0];h+='<div class="nc2"><span class="nn">'+i+'</span>'+half(FEM[i][1],FEM[i][2],FEM[i][0])+half(q[1],q[2],q[0])+'</div>'}
 h+='</div><p class="asm">Female form: phone numbers, the time, plain counting. Male form: counting male words, like shlosha shekalim. When unsure, use the female form.</p>';
 $('nbody').innerHTML=h;bind()}
function tens(){var h='<h2>11 to 19</h2><p class="asm" style="margin:0 0 6px">From 11 to 19 the female and male forms differ.</p>'+gp([11,12,13,14,15,16,17,18,19]);
 h+='<h2>Tens and hundreds</h2><p class="asm" style="margin:0 0 6px">Same for female and male.</p><div class="nlist">';[20,30,40,50,60,70,80,90,100,200,300,500,900].forEach(function(i){var w=nw(i);h+=row(i,w[0].replace(/[֑-ׇ]/g,''),w[1],w[0])});
 h+='</div><h2>Put them together</h2><p class="asm" style="margin:0 0 6px">Tens first, then ve (and) and the units: 25 is esrim ve-chamesh (female) or esrim ve-chamisha (male). Before a sh sound ve becomes u.</p>'+gp([21,22,35,48,67,99,125]);
 h+='<h2>Say any number</h2><div class="nany"><input id="ni" type="number" inputmode="numeric" min="0" max="999" placeholder="0 to 999"><button class="btn go" id="ng">'+ic()+' Say it</button></div><p class="asm" style="margin:4px 0 0">F is the female form, M is the male form.</p><div id="nout"></div>';
 $('nbody').innerHTML=h;bind();
 $('ng').onclick=function(){var n=Math.max(0,Math.min(999,parseInt($('ni').value||'0',10)));var a=nw(n,'f'),b=nw(n,'m');$('nout').innerHTML='<div class="nlist">'+row('F',a[0].replace(/[֑-ׇ]/g,''),a[1],a[0])+row('M',b[0].replace(/[֑-ׇ]/g,''),b[1],b[0])+'</div>';bind();say(a[0])}}
var BIG=[['1,000','אֶלֶף','elef'],['1,500','אֶלֶף חָמֵשׁ מֵאוֹת','elef chamesh meot'],['2,000','אַלְפַּיִם','alpayim'],['3,000','שְׁלוֹשֶׁת אֲלָפִים','shloshet alafim'],['5,000','חֲמֵשֶׁת אֲלָפִים','chameshet alafim'],['10,000','עֲשֶׂרֶת אֲלָפִים','aseret alafim'],['11,000','אַחַד עָשָׂר אֶלֶף','achad asar elef'],['20,000','עֶשְׂרִים אֶלֶף','esrim elef'],['100,000','מֵאָה אֶלֶף','mea elef']];
var MIL=[['1,000,000','מִילְיוֹן','milyon'],['2,000,000','שְׁנֵי מִילְיוֹן','shnei milyon'],['5,000,000','חֲמִשָּׁה מִילְיוֹן','chamisha milyon'],['1,000,000,000','מִילְיַארְד','milyard'],['2,000,000,000','שְׁנֵי מִילְיַארְד','shnei milyard']];
var DEC=[['','נְקֻדָּה','nekuda (point)'],['3.5','שָׁלוֹשׁ נְקֻדָּה חָמֵשׁ','shalosh nekuda chamesh'],['0.5','אֶפֶס נְקֻדָּה חָמֵשׁ','efes nekuda chamesh'],['2.75','שְׁתַּיִם נְקֻדָּה שֶׁבַע חָמֵשׁ','shtayim nekuda sheva chamesh'],['12.5','שְׁתֵּים עֶשְׂרֵה נְקֻדָּה חָמֵשׁ','shteim esre nekuda chamesh']];
var FRA=[['½','חֲצִי','chetsi (half)'],['¼','רֶבַע','reva (quarter)'],['⅓','שְׁלִישׁ','shlish (third)'],['50%','חֲמִשִּׁים אָחוּז','chamishim achuz (percent)']];
function rl(L,c){var h='<div class="nlist">';L.forEach(function(x){h+=row(x[0],x[1].replace(/[֑-ׇ]/g,''),x[2],x[1])});return h+'</div>'}
function big(){var h='<h2>Thousands</h2><p class="asm" style="margin:0 0 6px">One thousand is just elef, never echad elef. Two thousand is alpayim. From 3 to 10 the word for thousand changes to alafim.</p>'+rl(BIG,' nrb');
 h+='<h2>Millions and billions</h2><p class="asm" style="margin:0 0 6px">A million is milyon and a billion is milyard. Use the male form of the number before them: shlosha milyon.</p>'+rl(MIL,' nrb');
 h+='<h2>Decimal point</h2><p class="asm" style="margin:0 0 6px">Israelis write a point, like 3.5, and say nekuda. The digits after it are read one at a time.</p>'+rl(DEC,' nrb');
 h+='<h2>Halves, quarters and percent</h2>'+rl(FRA,' nrb');
 $('nbody').innerHTML=h;bind()}
function money(){var P=[5,10,12,15,20,25,35,50,80,100,150];var h='<h2>How much?</h2><div class="nlist">'+row('','כמה זה עולה?','kama ze oleh? (how much is it?)','כַּמָּה זֶה עוֹלֶה')+row('','כמה זה עולה לי?','kama ze oleh li? (how much do I owe?)','כַּמָּה זֶה עוֹלֶה לִי')+'</div>';
 h+='<h2>Prices</h2><p class="asm" style="margin:0 0 6px">In a shop people usually skip the word shekel. Twenty-five is just esrim ve-chamesh.</p><div class="nlist">';
 P.forEach(function(p){var w=nw(p);h+=row('₪'+p,w[0].replace(/[֑-ׇ]/g,''),w[1],w[0])});
 h+='</div><h2>The words</h2><div class="nlist">'+row('','שקל','shekel (one)','שֶׁקֶל')+row('','שקלים','shekalim (shekels)','שְׁקָלִים')+row('','אגורות','agorot (cents)','אֲגוֹרוֹת')+row('','עודף','odef (change)','עוֹדֶף')+row('','קבלה','kabalah (receipt)','קַבָּלָה')+row('','חשבונית','cheshbonit (tax invoice)','חֶשְׁבּוֹנִית')+row('','חשבון','cheshbon (the bill)','חֶשְׁבּוֹן')+'</div>';
 h+='<h2>VAT</h2><p class="asm" style="margin:0 0 6px">VAT is ma’am. It is 18% and shop prices already include it. For hotels and car rentals, ask whether it applies to tourists.</p><div class="nlist">'+row('','מע״מ','ma’am (VAT)','מַעַם')+row('','כולל מע״מ','kolel ma’am (VAT included)','כּוֹלֵל מַעַם')+row('','לא כולל מע״מ','lo kolel ma’am (plus VAT)','לֹא כּוֹלֵל מַעַם')+row('','אפשר חשבונית?','efshar cheshbonit? (can I have an invoice?)','אֶפְשָׁר חֶשְׁבּוֹנִית')+'</div>';
 h+='<h2>Coins</h2><div class="nlist">'+row('₪0.10','עשר אגורות','eser agorot','עֶשֶׂר אֲגוֹרוֹת')+row('₪0.50','חצי שקל','chetsi shekel','חֲצִי שֶׁקֶל')+row('₪1','שקל','shekel','שֶׁקֶל')+row('₪2','שני שקלים','shnei shekalim','שְׁנֵי שְׁקָלִים')+row('₪5','חמישה שקלים','chamisha shekalim','חֲמִשָּׁה שְׁקָלִים')+row('₪10','עשרה שקלים','asara shekalim','עֲשָׂרָה שְׁקָלִים')+'</div>';
 h+='<h2>Notes</h2><p class="asm" style="margin:0 0 6px">Banknotes are shtarot. People often drop the word shekel.</p><div class="nlist">'+row('₪20','עשרים שקל','esrim shekel','עֶשְׂרִים שֶׁקֶל')+row('₪50','חמישים שקל','chamishim shekel','חֲמִשִּׁים שֶׁקֶל')+row('₪100','מאה שקל','mea shekel','מֵאָה שֶׁקֶל')+row('₪200','מאתיים שקל','matayim shekel','מָאתַיִם שֶׁקֶל')+'</div>';
 h+='<h2>Plus and minus</h2><p class="asm" style="margin:0 0 6px">Plus and minus are used for weather and for the bank balance. In sums, plus is ve-od (and more) and minus is pachot (less).</p><div class="nlist">'+row('+','פלוס','plus','פְּלוּס')+row('−','מינוס','minus','מִינוּס')+row('+30','פלוס שלושים מעלות','plus shloshim maalot (30 degrees)','פְּלוּס שְׁלוֹשִׁים מַעֲלוֹת')+row('−5','מינוס חמש מעלות','minus chamesh maalot (−5 degrees)','מִינוּס חָמֵשׁ מַעֲלוֹת')+row('','אני במינוס','ani be-minus (I am overdrawn)','אֲנִי בְּמִינוּס')+row('2+3','שתיים ועוד שלוש','shtayim ve-od shalosh','שְׁתַּיִם וְעוֹד שָׁלוֹשׁ')+row('5−2','חמש פחות שתיים','chamesh pachot shtayim','חָמֵשׁ פָּחוֹת שְׁתַּיִם')+'</div>';
 $('nbody').innerHTML=h;bind()}
var HW=['','אַחַת','שְׁתַּיִם','שָׁלוֹשׁ','אַרְבַּע','חָמֵשׁ','שֵׁשׁ','שֶׁבַע','שְׁמוֹנֶה','תֵּשַׁע','עֶשֶׂר','אַחַת עֶשְׂרֵה','שְׁתֵּים עֶשְׂרֵה'];
var HT=['','achat','shtayim','shalosh','arba','chamesh','shesh','sheva','shmone','tesha','eser','achat esre','shteim esre'];
function tw(h,m){var nx=h%12+1;if(m==0)return ['הַשָּׁעָה '+HW[h],'ha-shaa '+HT[h]];if(m==15)return [HW[h]+' וָרֶבַע',HT[h]+' va-reva'];if(m==30)return [HW[h]+' וָחֵצִי',HT[h]+' va-chetsi'];return ['רֶבַע לְ'+HW[nx],'reva le-'+HT[nx]]}
function tm(h,m){return h+':'+(m==45?'45':(m<10?'0'+m:m))}
function phone(){var d='05'+Math.floor(Math.random()*6+0);for(var i=0;i<7;i++)d+=Math.floor(Math.random()*10);return d}
var ph=phone();
function clock(){var h='<h2>What time is it?</h2><div class="nlist">'+row('','מה השעה?','ma ha-shaa? (what time is it?)','מָה הַשָּׁעָה')+row('','באיזו שעה?','be-eizo shaa? (at what time?)','בְּאֵיזוֹ שָׁעָה')+'</div><h2>Say the time</h2><div class="nlist">';
 [[3,0],[3,15],[3,30],[2,45],[8,0],[10,30],[12,15]].forEach(function(x){var w=tw(x[0],x[1]);h+=row(tm(x[0],x[1]),w[0].replace(/[֑-ׇ]/g,''),w[1],w[0])});
 h+='</div><p class="asm">The hour uses the female counting form: shalosh, not shlosha. For 2:45 you say a quarter to three.</p><h2>24-hour and 12-hour clocks</h2><p class="asm" style="margin:0 0 6px">Both are in use. Trains, buses, flights, appointments and the army use the 24-hour clock, like 15:30. In conversation people use the 12-hour clock and add the part of the day, because Hebrew has no am or pm. To convert, take away 12: 15:30 is half past three.</p><div class="nlist">'+row('7:00','שבע בבוקר','sheva ba-boker (7 am)','שֶׁבַע בַּבֹּקֶר')+row('1:00','אחת בצהריים','achat ba-tzohorayim (1 pm)','אַחַת בַּצָּהֳרַיִם')+row('3:30','שלוש וחצי אחר הצהריים','shalosh va-chetsi achar ha-tzohorayim (3:30 pm)','שָׁלוֹשׁ וָחֵצִי אַחַר הַצָּהֳרַיִם')+row('7:00','שבע בערב','sheva ba-erev (7 pm)','שֶׁבַע בָּעֶרֶב')+row('11:00','אחת עשרה בלילה','achat esre ba-laila (11 pm)','אַחַת עֶשְׂרֵה בַּלַּיְלָה')+'</div><h2>Phone numbers</h2><p class="asm" style="margin:0 0 6px">Israelis read them one digit at a time. Tap to hear it, then try another.</p><div id="pn"></div>';
 $('nbody').innerHTML=h;bind();showph()}
function showph(){var ds=ph.split('').map(function(c){return +c});var he=ds.map(function(n){return FEM[n][1]}).join(' ');var tr=ds.map(function(n){return FEM[n][2]}).join(' ');var sp=ds.map(function(n){return FEM[n][0]}).join(', ');
 $('pn').innerHTML='<div class="nphone"><div class="nbig">'+ph.slice(0,3)+'-'+ph.slice(3,6)+'-'+ph.slice(6)+'</div><div class="nh" lang="he" dir="rtl" style="font-size:20px">'+he+'</div><div class="nt" style="white-space:normal">'+esc(tr)+'</div><div class="arow"><button class="btn go" id="pp">'+ic()+' Hear it</button><button class="btn" id="pq">New number</button></div></div>';
 $('pp').onclick=function(){say(sp)};$('pq').onclick=function(){ph=phone();showph();say(ph.split('').map(function(c){return FEM[+c][0]}).join(', '))}}
var Q=[],qi=0,sc=0,ans=false;function shuf(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function ri(a,b){return a+Math.floor(Math.random()*(b-a+1))}
function newQ(){Q=[];
 for(var i=0;i<4;i++){var n=ri(1,99),w=nw(n),o=[n];while(o.length<3){var x=n+ri(-12,12);if(x>0&&x<100&&o.indexOf(x)<0)o.push(x);if(Math.random()<.3){var sw=(n%10)*10+Math.floor(n/10);if(sw>0&&sw!=n&&o.indexOf(sw)<0&&o.length<3)o.push(sw)}}Q.push({s:w[0],a:String(n),o:shuf(o).map(String),p:'Which number is this?'})}
 for(var j=0;j<3;j++){var p=[5,10,15,20,25,30,35,40,45,50,60,75,80,90,100,120,150][ri(0,16)],w2=nw(p),o2=[p];while(o2.length<3){var y=p+[-10,-5,5,10,15,-15,20][ri(0,6)];if(y>0&&o2.indexOf(y)<0)o2.push(y)}Q.push({s:w2[0]+' שְׁקָלִים',a:'₪'+p,o:shuf(o2).map(function(v){return '₪'+v}),p:'How much is it?'})}
 for(var k=0;k<3;k++){var h=ri(1,12),m=[0,15,30,45][ri(0,3)],w3=tw(h,m),o3=[tm(h,m)];while(o3.length<3){var h2=ri(1,12),m2=[0,15,30,45][ri(0,3)],t2=tm(h2,m2);if(o3.indexOf(t2)<0)o3.push(t2)}Q.push({s:w3[0],a:tm(h,m),o:shuf(o3),p:'What time is it?'})}
 Q=shuf(Q);qi=0;sc=0}
function quiz(){if(!Q.length)newQ();if(qi>=Q.length){$('nbody').innerHTML='<div class="asgn"><h2>Done</h2><p class="asd">You scored '+sc+' of '+Q.length+'.</p><button class="btn go big" id="qr">Try again</button></div>';$('qr').onclick=function(){newQ();quiz()};return}
 var q=Q[qi];$('nbody').innerHTML='<p class="asm">Question '+(qi+1)+' of '+Q.length+'</p><div class="asgn"><p class="asd">'+q.p+'</p><button class="btn go big" id="qp">'+ic()+' Hear it</button></div><div class="aopts">'+q.o.map(function(o){return '<button class="ao" data-v="'+esc(o)+'">'+esc(o)+'</button>'}).join('')+'</div><div id="qf" class="asm"></div><div class="arow"><button class="btn go" id="qn" hidden>Next</button></div>';
 ans=false;$('qp').onclick=function(){say(q.s)};say(q.s);
 document.querySelectorAll('.ao').forEach(function(b){b.onclick=function(){if(ans)return;ans=true;var ok=b.getAttribute('data-v')==q.a;if(ok)sc++;document.querySelectorAll('.ao').forEach(function(x){if(x.getAttribute('data-v')==q.a)x.classList.add('ok')});if(!ok)b.classList.add('no');var f=$('qf');f.textContent=ok?'Correct!':'Incorrect. The answer is '+q.a+'.';f.className='asm qfb '+(ok?'qok':'qno');var done=false,go=function(){if(done)return;done=true;clearTimeout(tm);qi++;quiz()},tm=setTimeout(go,ok?1100:2000);$('qn').hidden=false;$('qn').onclick=go}})}
function draw(){tabs();if(tab=='c')count();else if(tab=='t')tens();else if(tab=='b')big();else if(tab=='m')money();else if(tab=='k')clock();else quiz()}
draw()})();
</script>"""
NCSS = """<style>
.ab .nhd{display:grid;grid-template-columns:34px 1fr 1fr;gap:6px;font-size:15px;font-weight:800;color:#ffc700;text-align:center;margin:0 0 5px}.ab .nhd span:first-child{grid-column:2}
.ab .nc2{display:grid;grid-template-columns:34px 1fr 1fr;gap:6px;align-items:center;margin-bottom:5px}
.ab .nn{color:#fff;font-weight:800;font-size:16px;min-width:34px;text-align:center}
.ab .nr{display:flex;align-items:center;gap:10px;width:100%;padding:7px 10px;border:2px solid transparent;border-radius:10px;background:rgba(255,255,255,.1);color:#fff;font-family:inherit;cursor:pointer;text-align:left}
.ab .nr.half{flex-direction:column;gap:0;padding:5px 4px;text-align:center}.ab .nr.half{position:relative;padding-right:22px!important}.ab .nr.half .np{position:absolute;right:6px;top:50%;transform:translateY(-50%)}.ab .nr.half .np svg{width:14px;height:14px}.ab .nr.off{visibility:hidden}.ab .nr:active{border-color:#ffc700}
.ab .nh{color:#ffc700;font-size:22px;font-weight:700;flex:1;text-align:right}.ab .nr.half .nh{text-align:center;flex:none}.ab .nt{font-size:13px;opacity:.9}.ab .nr:not(.half) .nt{flex:1.2}
.ab .np{display:inline-flex;color:#ffc700}.ab .nlist{display:grid;gap:5px;margin-bottom:6px}.ab .nlist .nn{min-width:44px}
.ab .nany{display:flex;gap:8px;align-items:center}.ab .nany input{flex:1;padding:9px 10px;border-radius:10px;border:2px solid #f8ba2f;background:#fff;color:#0a2566;font-size:16px;font-weight:700}
.ab .nphone{text-align:center;background:rgba(255,255,255,.08);border-radius:10px;padding:10px}.ab .nbig{color:#ffc700;font-size:30px;font-weight:800;letter-spacing:1px;direction:ltr}
.ab .nr.half .nh{font-size:19px}.ab .nrb .nn{min-width:80px;font-size:12px;text-align:left}.ab .nrb .nh{font-size:17px}.ab .nrb .nt{font-size:15px}
.ab .one .nr.half{flex-direction:row;justify-content:center;align-items:baseline;gap:8px;padding:3px 4px}.ab .one .nr.half .nh{font-size:20px;line-height:1.2}.ab .one .nr.half .nt{font-size:20px;font-weight:700;opacity:1;color:#fff}@media(max-width:360px){.ab .one .nr.half .nh,.ab .one .nr.half .nt{font-size:16px}.ab .one .nr.half{gap:5px}}.ab .qfb{font-size:18px;font-weight:800;text-align:center;margin:6px 0}.ab .qok{color:#7dffa0}.ab .qno{color:#ffb4a8}.ab .one .nc2{margin-bottom:3px}
.ab .nlist .nr:not(.half){gap:8px}.ab .nlist .nr:not(.half) .nh{font-size:19px;flex:0 1 auto;margin-left:auto}.ab .nlist .nr:not(.half) .nt{font-size:17px;font-weight:700;opacity:1;flex:0 1 auto;margin-right:auto;text-align:left}.ab .nlist .nr:not(.half) .np{margin-left:0}.ab .nlist .nn{min-width:38px}.ab .ng{font-size:11.5px;font-weight:400;font-style:normal;opacity:.85}.ab .nlist .nr.nrb{display:grid;grid-template-columns:76px 1fr 24px;align-items:center;gap:0 8px;padding:7px 10px;text-align:center}.ab .nlist .nr.nrb .nn{grid-column:1;grid-row:1/span 2;min-width:0;font-size:14px;text-align:left}.ab .nlist .nr.nrb .nh{grid-column:2;grid-row:1;font-size:18px;margin:0;text-align:center;line-height:1.25}.ab .nlist .nr.nrb .nt{grid-column:2;grid-row:2;font-size:17px;margin:0;text-align:center;line-height:1.25}.ab .nlist .nr.nrb .ng{font-size:13.5px}.ab .nlist .nr.nrb .np{grid-column:3;grid-row:1/span 2}@media(max-width:360px){.ab .nlist .nr.nrb{grid-template-columns:auto 1fr 18px;gap:0 6px;padding:7px 8px}}
.ab .ncount:not(.one) .nr.half{flex-direction:row;flex-wrap:wrap;justify-content:center;align-items:baseline;gap:0 6px;padding:3px 3px}.ab .ncount:not(.one) .nr.half .nh{font-size:16px;line-height:1.25}.ab .ncount:not(.one) .nr.half .nt{font-size:16px;font-weight:700;opacity:1;color:#fff}
.ab .btn:not(.go){background:#fff;box-shadow:0 3px 0 #9aa4bf}
/* Shared word row: English or number on the left, Hebrew on the right with the transliteration under it, play icon in a fixed column at the right edge. */
.ab .wr{display:grid;grid-template-columns:minmax(0,1fr) auto 18px;align-items:center;gap:12px;width:100%;box-sizing:border-box;min-height:56px;padding:7px 12px 7px 14px;margin:0;border:2px solid transparent;border-radius:10px;background:rgba(255,255,255,.1);color:#fff;font:inherit;text-align:left;cursor:pointer}.ab .wr:active{border-color:#ffc700}.ab .wl{display:flex;align-items:baseline;flex-wrap:wrap;gap:2px 10px;min-width:0}.ab .wn{font:800 20px/1.2 system-ui,-apple-system,'Segoe UI',sans-serif;color:#fff;white-space:nowrap;min-width:64px;font-variant-numeric:tabular-nums}.ab .we2{display:block;font-size:14px;font-weight:600;opacity:.85;margin-top:1px}.ab .we{font-size:16px;font-weight:700;line-height:1.3;color:#fff}.ab .ww{display:flex;flex-direction:column;align-items:flex-end;text-align:right;max-width:100%;min-width:0}.ab .wh{font-size:21px;font-weight:700;line-height:1.25;color:#ffc700}.ab .wt{font-size:14px;font-weight:600;line-height:1.3;color:#e8edff;direction:ltr}.ab .wp{display:flex;justify-content:center;color:#ffc700}.ab .wp svg{width:18px;height:18px}.ab .wr.wc{grid-template-columns:minmax(0,1fr) 18px;gap:6px;min-height:54px;padding:6px 12px 6px 10px}.ab .wr.wc .ww{align-items:center;text-align:center}.ab .wr.wc .wh{font-size:18px;white-space:nowrap}.ab .wr.wc{gap:8px}.ab .nlist{gap:6px}.ab .nc2{margin-bottom:6px}.ab .ncount .nc2 .nn{font-size:16px}.ab .wr{grid-template-columns:minmax(0,1fr) auto 30px}.ab .wp{width:30px;height:30px;border-radius:50%;background:#ffc700;color:#0a2566;align-items:center;box-shadow:0 2px 0 #b8900a}.ab .wp svg{width:16px;height:16px;margin-left:2px}.ab .wr:active .wp{transform:translateY(1px);box-shadow:none}.ab .wr.wc{grid-template-columns:minmax(0,1fr) 27px;padding:6px 12px 6px 6px}.ab .wr.wc .wp{width:27px;height:27px}.ab .wr.wc .wp svg{width:14px;height:14px}@media(max-width:360px){.ab .wr,.ab .wr.wc{gap:8px;padding:6px 10px 6px 10px}.ab .we{font-size:15px}.ab .wh{font-size:19px}.ab .wr.wc .wh{font-size:16px}.ab .wr{grid-template-columns:minmax(0,1fr) auto 27px}.ab .wp{width:27px;height:27px}.ab .wr.wc{grid-template-columns:minmax(0,1fr) 24px;gap:4px;padding:5px 10px 5px 3px}.ab .wr.wc .wt{font-size:13px}.ab .wr.wc .wp{width:24px;height:24px}.ab .wr.wc .wp svg{width:13px;height:13px}.ab .wt{font-size:13.5px}.ab .nc2,.ab .nhd{grid-template-columns:24px 1fr 1fr;gap:5px}}
</style>"""
def numbers_app():
    body = ('<div class="hubslide ab"><h1>Hebrew Numbers</h1><p class="lead">Count, pay and tell the time. Tap any number to hear it.</p>'
            '<div class="ctabs" id="ntabs"></div><div id="nbody"></div><noscript><p>The numbers module needs JavaScript.</p></noscript>'
            + NJS + '<script src="/hebrew/say.js" defer></script><p class="small"><a href="/hebrew/">All Hebrew</a></p></div>' + AB_REG.replace('/hebrew/alphabet/', '/hebrew/numbers/'))
    css = CSS + ABCSS + ABFULL + NCSS
    pwa = AB_PWA.replace('/hebrew/alphabet/', '/hebrew/numbers/').replace('Aleph-Taf', 'Hebrew Numbers')
    wr('hebrew/numbers/index.html', page('Hebrew Numbers: counting, prices, time and phone numbers', 'Learn Hebrew numbers for travelers: counting with gender, prices, telling the time and phone numbers. Installs as an app on your phone.', 'https://israelnowlej.com/hebrew/numbers/', body, css + pwa))
    man = {"name": "Hebrew Numbers", "short_name": "Numbers", "description": "Count, pay and tell the time in Hebrew.", "lang": "en", "dir": "ltr",
           "start_url": "/hebrew/numbers/?source=app", "scope": "/hebrew/numbers/", "display": "standalone", "orientation": "portrait", "background_color": "#0a2566", "theme_color": "#0a2566",
           "icons": [{"src": "/hebrew/numbers/icons/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/hebrew/numbers/icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/hebrew/numbers/icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    wr('hebrew/numbers/manifest.webmanifest', json.dumps(man, indent=1))
    pg = rd('hebrew/numbers/index.html'); ver = hashlib.md5(pg.encode('utf-8')).hexdigest()[:10]
    assets = {'/hebrew/say.js', '/hebrew/numbers/manifest.webmanifest', '/hebrew/numbers/icons/icon-192.png', '/hebrew/numbers/icons/icon-512.png', '/hebrew/numbers/icons/apple-touch-icon.png'}
    for m in re.finditer(r'<link[^>]+href="(/[^"#]+)"[^>]*>|<script[^>]+src="(/[^"]+)"|<img[^>]+src="(/[^"]+)"', pg):
        a = next(g for g in m.groups() if g)
        if re.search(r'\.(css|js|png|jpg|jpeg|svg|webp|ico|json|woff2?)(\?|$)', a): assets.add(a)
    sw = rd('hebrew/alphabet/sw.js')
    sw = re.sub(r'const V="ea-[0-9a-f]+",PRE=\[.*?\];', 'const V="en-' + ver + '",PRE=' + json.dumps(sorted({'/hebrew/numbers/'} | assets)) + ';', sw, 1, flags=re.S)
    sw = sw.replace('startsWith("ea-")', 'startsWith("en-")').replace('/hebrew/alphabet/', '/hebrew/numbers/')
    wr('hebrew/numbers/sw.js', sw)
numbers_app()
