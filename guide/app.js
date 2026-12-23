"use strict";
const navText={zh:{switch:"EN",theme:"深色",light:"浅色"},en:{switch:"中文",theme:"Dark",light:"Light"}};
const c=window.COURSE, all=window.ENTRIES;
const $=id=>document.getElementById(id);
const loc=new URL(location.href);
let en=loc.searchParams.get("lang")==="en", dark=loc.searchParams.has("theme")?loc.searchParams.get("theme")==="dark":matchMedia("(prefers-color-scheme:dark)").matches;
const t=(zh,eng)=>en?eng:zh, pair=a=>a[Number(en)];
const msg=(id,text)=>$(id).textContent=text;
const add=(parent,tag,text,cls)=>{
 const el=document.createElement(tag);
 el.textContent=text;
 if(cls)el.className=cls;
 parent.appendChild(el);
 return el;
};
const toggle=(button,yes)=>button.setAttribute("aria-pressed",String(yes));
const norm=s=>s.normalize("NFKC").toLowerCase().replace(/[\s·–—-]/gu,"");
let selected=all.find(x=>x.id===loc.searchParams.get("id"))||all.find(x=>x.id===c.first)||all[0],mode="question";
function sync(){
 loc.searchParams.set("lang",en?"en":"zh");
 loc.searchParams.set("theme",dark?"dark":"light");
 if(selected)loc.searchParams.set("id",selected.id);
 else loc.searchParams.delete("id");
 loc.hash=location.hash;
 if(location.protocol!=="file:")history.replaceState(null,"",loc);
}
function link(el,url,label){
 el.href=url;el.textContent=label;
}
function prompt(item,cmd){
 const intent=c.drill?(mode==="question"?
 t("只返回题面、题图路径、题号和题源。保留原条件，等我作答后再给提示或解答。","Return only the problem, figure paths, ID and source. Preserve the given conditions. Wait for my attempt before giving hints or solutions."):
 t("只解释选定的"+pair(c.views[mode])+"，标明题源及 answer.origin。","Explain only the requested view ("+pair(c.views[mode])+"). Cite the source and answer.origin.")):
 pair(item.request);
 return t("使用 "+c.repo+" 的本地副本。先读 AGENTS.md，保留已有改动。在仓库根目录运行 "+cmd+"。"+intent+"附上实测命令和出处。"+c.guard[0]+" 执行失败就报告原因。",
 "Use a local checkout of "+c.repo+". Read AGENTS.md and preserve existing changes. From the root run "+cmd+". "+intent+" Cite the command and sources. "+c.guard[1]+" Report any failure.");
}
function pick(){
 msg("confirmation","");
 const panel=$("selection"), methods=$("methods");
 panel.replaceChildren();methods.replaceChildren();
 const none=!selected;
 for(const id of ["copy","prompt-copy"])$(id).disabled=none;
 $("visit").hidden=none;
 if(none){
  add(panel,"b",t("没有找到匹配内容","No matching results"));
  msg("note",t("试试更短的关键词，或清除搜索框。","Shorten or clear the search term."));
  msg("example","—");msg("prompt","—");return;
 }
 const x=selected;
 add(panel,"span",x.id,"tag");
 add(panel,"b",t(x.title,x.en));
 add(panel,"p",c.drill?x.source.section+" · "+x.source.page:pair(x.evidence));
 if(c.drill){
  for(const view of ["question",...x.methods]){
   const b=add(methods,"button",pair(c.views[view]));
   toggle(b,view===mode);
   b.onclick=()=>{mode=view;pick();methods.querySelector('[aria-pressed="true"]').focus({preventScroll:true})};
  }
 }
 const cmd=c.drill?"node cli.mjs show "+x.id+(mode==="question"?"":" "+mode):x.command;
 const note=c.drill?(mode==="question"?t("先独立作答。此命令只取题面和出处。","Try it first. This command retrieves the prompt and source only."):t("这条命令包含所选解答。","This command includes the selected answer.")):pair(x.expected);
 msg("note",note);
 link($("visit"),c.drill?"../?q="+encodeURIComponent(x.id):x.url,c.drill?t("打开练习题 ↗","Open exercise ↗"):t("查看源文件 ↗","Inspect source ↗"));
 msg("example",cmd);msg("prompt",prompt(x,cmd));
}
function find(reset){
 const terms=$("lookup").value.trim().split(/\s+/u).map(norm).filter(Boolean);
 const matches=all.filter(x=>{
  const text=norm([x.id,x.title,x.en,...(x.tags||[]),x.chapter,x.source?.section,x.path].join("|"));
  return terms.every(k=>text.includes(k));
 });
 const exact=matches.find(x=>x.id.toLowerCase()===$("lookup").value.trim().toLowerCase());
 if(exact)selected=exact;
 else if(reset||!matches.includes(selected))selected=matches[0];
 if(reset)mode="question";
 msg("hits",matches.length+" / "+all.length);
 const block=$("items");
 block.replaceChildren();
 for(const x of matches){
  const b=add(block,"button","");
  add(b,"span",x.id,"tag");add(b,"span",t(x.title,x.en));
  toggle(b,x===selected);
  b.onclick=()=>{
   selected=x;mode="question";
   for(const other of block.children)toggle(other,other===b);
   pick();sync();
  };
 }
 const chosen=block.querySelector('[aria-pressed="true"]');
 if(chosen)block.scrollTop=Math.max(0,chosen.offsetTop-block.firstElementChild.offsetTop-50);
 pick();
}
const edition=window.PRODUCT_DATA;
const features=[
 {n:1,p:4,head:["上次是谁剪的？","Who cut it last time?"],title:["步行街理发店","Barbershop"],lead:["提前两天约，剪一次八十八。眼镜还没戴稳，陆国富已经开始点评上一位理发师的手艺。","Lu Guofu asks for two days’ notice and charges 88 yuan a cut. He puts the customer’s glasses back on and starts critiquing the last barber."]},
 {n:15,p:4,head:["第一碗馄饨，怎么就散了？","Why won’t the wontons hold?"],title:["早市馄饨铺","Wonton stall"],lead:["陈禾头一回独自包馄饨。捞起半勺碎皮，他的耳根红了。老客赵叔夸汤味鲜，话还没说完。","Chen He is folding wontons on his own for the first time. The ladle comes up full of broken wrappers. Zhao likes the soup, but there’s more to his verdict."]},
 {n:17,p:4,head:["两桌变四桌，谁来签字？","Two tables become four. Who signs?"],title:["联谊宴主桌","Banquet"],lead:["联谊宴的六百块订金刚入账，后厨黑板上的桌数就变了。王二丫抬起头，盯着加桌签字的地方。","The deposit is barely in the ledger when someone changes the number of tables on the kitchen board. Wang Erya watches the signature line."]},
 {n:21,p:1,head:["人还没来，怎么拍出烟火气？","How do you photograph a crowd that isn’t there?"],title:["夜市试营业","Night market"],lead:["试营业前，夜市入口还空着。于长明听见一声铁板响，转身就喊推车的老许。跟着 A01 这个摊位读下去。","It’s quiet at the entrance to the new night market. A griddle sizzles and the organiser turns to a cart vendor. Follow stand A01 to see what happens next."]}
];
const two=n=>String(n).padStart(2,"0");
const chapterBy=n=>edition.chapters[n-1];
const chapterPath=ch=>"../chapters/"+ch.slug+"/";
const locationFor=(ch,n,type="panel")=>chapterPath(ch)+(n?"#"+type+"-"+two(n):"");
const cleanTitle=ch=>ch.title.replace(/^第.+?话[：:]/u,"");
const queryText=s=>s.trim().normalize("NFKC").toLowerCase().replace(/\s+/gu," ");
let currentFeature=features.find(x=>String(x.n)===loc.searchParams.get("ch"))||features[1];
let sceneNo=Number(loc.searchParams.get("panel"));
if(!Number.isInteger(sceneNo)||sceneNo<1||sceneNo>chapterBy(currentFeature.n).panels.length)sceneNo=currentFeature.p;
let exampleRef=[3,15,20].find(n=>String(n)===loc.searchParams.get("ref"))||3;
let term=(loc.searchParams.get("q")??"夹不起来").slice(0,80);
let currentHit=null,shown=20;
function scene(){
 const ch=chapterBy(currentFeature.n),panel=ch.panels[sceneNo-1];
 const no=two(ch.number),index=two(sceneNo);
 msg("scene-head",pair(currentFeature.head));msg("scene-lead",pair(currentFeature.lead));
 for(const b of document.querySelectorAll("[data-ch]"))toggle(b,Number(b.dataset.ch)===ch.number);
 msg("scene-caption",t("第 "+ch.number+" 话","Ch. "+no)+"　"+pair(currentFeature.title));
 msg("folio",index+" / "+ch.panels.length);
 $("scene-image").alt=panel.alt;
 $("scene-image").src=chapterPath(ch)+"panels/"+index+".webp";
 $("original-panel").href=locationFor(ch,sceneNo);
 $("read-here").href=locationFor(ch,sceneNo);
 $("passage-link").href=locationFor(ch,sceneNo,"text");
 msg("passage",panel.transcript);
 $("back-panel").disabled=sceneNo===1;
 $("next-panel").disabled=sceneNo===ch.panels.length;
}
function movePanel(n){
 sceneNo=n;
 loc.searchParams.set("ch",currentFeature.n);
 loc.searchParams.set("panel",sceneNo);sync();scene();
}
function matchStory(){
 const q=queryText(term),matches=[];
 if(q){
   const includes=s=>queryText(s).includes(q);
   for(const ch of edition.chapters){
     if([ch.title,ch.arc,...ch.cast].some(includes))matches.push({ch,index:0});
     for(const panel of ch.panels){
       if([panel.transcript,panel.beat,panel.alt].some(includes))matches.push({ch,index:panel.number});
     }
   }
 }
 return matches;
}
function showHit(hit){
 currentHit=hit;
 $("selected-scene").hidden=!hit;$("no-scenes").hidden=!!hit;
 if(!hit){
   msg("no-scenes",queryText(term)?t("没查到这几个字。去掉标点或换成摊位号、人物名试试。","No matches. Try a shorter phrase, a Chinese name or a stall number."):t("输入一个词，或在上面挑一句。","Enter a phrase or pick a sample."));
   return;
 }
 const {ch,index}=hit;
 const address=locationFor(ch,index),panel=ch.panels[index-1];
 msg("found-label",t("第 "+ch.season+" 季 · 第 "+ch.number+" 话","Season "+ch.season+" · Chapter "+ch.number));
 msg("found-n",index?t("第 "+index+" 幅","Panel "+index):t("篇目","Chapter"));
 msg("found-title",cleanTitle(ch));
 $("open-line").hidden=!panel;
 msg("found-line",panel?.transcript||"");
 msg("found-note",!panel?t("标题、篇名或人名中有这个词。打开本话从第一幅读起。","The term matches a title, arc or cast member. Open the chapter at the first panel."):
  queryText(panel.transcript).includes(queryText(term))?t("文字稿中有这几个字。引用时请区分对白、旁白和动作说明。","The term is in the transcript. Check whether it’s speech, narration or a stage direction."):
  t("命中画面说明，文字稿中没有这几个字。","Found in a scene description only. This phrase is absent from the transcript."));
 $("found-link").href=address;
 $("found-text").href=locationFor(ch,index||1,"text");
 const cmd="python tools/panels.py "+(panel?"cite "+ch.number+" "+index:"sources "+ch.number);
 msg("citation-command",cmd);
 $("take-code").onclick=()=>take(cmd);
 const url=new URL(address,"https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/");
 $("copy-cite").onclick=()=>take(["第 "+ch.number+" 话 · "+cleanTitle(ch)+(index?" · 第 "+index+" 幅":""),url.href,edition.credit,edition.project,"CC BY-NC-ND 4.0 · "+edition.license].join("\n"));
 for(const opt of $("found").children)toggle(opt,opt.dataset.match===ch.number+"-"+index);
}
function renderMatches(){
 const matches=matchStory();
 const list=$("found");list.replaceChildren();
 msg("match-n",matches.length+t(" 处匹配",matches.length===1?" match":" matches"));
 for(const b of document.querySelectorAll("[data-word]"))toggle(b,queryText(term)===queryText(b.dataset.word));
 for(const row of matches.slice(0,shown)){
   const b=add(list,"button","");
   b.dataset.match=row.ch.number+"-"+row.index;
   add(b,"span",two(row.ch.number)+" / "+(row.index?two(row.index):"—"),"page-n");
   const title=add(b,"span",cleanTitle(row.ch));title.lang="zh-CN";
   b.onclick=()=>{
     $("open-line").open=false;
     showHit(row);
     if(matchMedia("(max-width:780px)").matches)$("selected-scene").scrollIntoView({block:"nearest"});
   };
 }
 $("more-scenes").hidden=matches.length<=shown;
 showHit(matches.find(m=>m.ch===currentHit?.ch&&m.index===currentHit.index)||matches[0]);
}
function setTerm(value){
 term=value;shown=20;currentHit=null;$("open-line").open=false;$("terms").value=value;
 // Typed searches stay on this page. Only the four public sample words get permalinks.
 if([...document.querySelectorAll("[data-word]")].some(el=>el.dataset.word===term))loc.searchParams.set("q",term);
 else loc.searchParams.delete("q");
 sync();renderMatches();
}
function reference(){
 const ch=chapterBy(exampleRef);
 for(const b of document.querySelectorAll("[data-ref]"))toggle(b,Number(b.dataset.ref)===ch.number);
 const notes={
  3:[["同一桌的两个人","Two at the same table"],["火锅桌上放着一把车钥匙。想追到第 47 篇，请先看 0098 冯玉树。0006 也曾标过 47，图鉴中暂时无法核实。","A car key sits on the hot-pot table. To trace work 47, start with Feng Yushu (0098). Its connection with 0006 is still unconfirmed."],"work-47"],
  15:[["没借用图鉴里的角色","An original cast"],["陈禾、钟姨和赵叔都在这次早市里。第二季四个故事使用原创虚构人物，查不到图鉴编号也能直接引用本话。","Chen He, Aunt Zhong and Zhao were written for this story. Season two uses original fictional characters. Cite the chapter directly."],"wonton"],
  20:[["一个人物类型，一桌客人","A type of character, a room of guests"],["这一话参考了 0119 号档案。第 16 和 18 篇是直接关联，70 只见于背景材料。你在出场名单里找不到“县城讲面子的人”这个名字。","Profile 0119 lists works 16 and 18 directly. Work 70 appears only in the background notes. The profile label is absent from the cast."],"cast"]
 }[exampleRef];
 msg("source-code",t("第 "+ch.number+" 话","CHAPTER "+two(ch.number)));
 msg("character-head",pair(notes[0]));msg("character-copy",pair(notes[1]));
 msg("story-cast",t("出场人物　","Cast　")+ch.cast.join("、"));
 $("go-refs").href=chapterPath(ch)+"#references";
 $("source-prompt").dataset.prompt=notes[2];
 msg("record-head",t("图鉴材料","Gallery references")+" · "+ch.references.length);
 const rows=$("record-rows");rows.replaceChildren();
 for(const ref of ch.references){
   const line=add(rows,"div","","index-row");
   const anchor=add(line,"a",ref.id+" "+ref.name+" ↗");anchor.href=ref.url;
   const tags=add(line,"div","");
   for(const [key,label] of [["direct",t("索引","Works")],["note",t("背景","Notes")],["review",t("待核","Pending")]]){
     if(ref[key].length)add(tags,"span",label+" "+ref[key].join(", "),key);
   }
 }
 if(!ch.references.length)add(rows,"p",t("这话没有图鉴参考材料。请用话数和幅号引用。","No gallery sources. Use the chapter and panel numbers to cite this story."));
}
function product(){
 for(const b of document.querySelectorAll("[data-ch]"))b.onclick=()=>{
   currentFeature=features.find(x=>x.n===+b.dataset.ch);movePanel(currentFeature.p);
   if(matchMedia("(max-width:780px)").matches)document.querySelector(".scene-nav").scrollIntoView({block:"start"});
 };
 $("next-panel").onclick=()=>movePanel(sceneNo+1);
 $("back-panel").onclick=()=>movePanel(sceneNo-1);
 $("here-text").onclick=()=>{
   const line=$("transcript-line");line.hidden=!line.hidden;
   $("here-text").setAttribute("aria-expanded",String(!line.hidden));
   if(!line.hidden)line.scrollIntoView({block:"nearest"});
 };
 $("terms").value=term;
 $("terms").oninput=e=>setTerm(e.target.value);
 $("wipe").onclick=()=>{setTerm("");$("terms").focus()};
 $("more-scenes").onclick=()=>{shown+=20;renderMatches();$("found").lastElementChild.scrollIntoView({block:"nearest"})};
 for(const b of document.querySelectorAll("[data-word]"))b.onclick=()=>setTerm(b.dataset.word);
 for(const b of document.querySelectorAll("[data-ref]"))b.onclick=()=>{
   exampleRef=+b.dataset.ref;
   loc.searchParams.set("ref",String(exampleRef));sync();reference();
 };
 scene();renderMatches();reference();
}

function render(){
 document.documentElement.lang=en?"en":"zh-CN";
 document.documentElement.dataset.theme=dark?"dark":"light";
 document.title=c.name+" · "+pair(c.title);
 const nav=navText[en?"en":"zh"];
 msg("language",nav.switch);msg("theme",dark?nav.light:nav.theme);
 toggle($("theme"),dark);
 msg("runtime",c.runtime);
 msg("heading",pair(c.heading)); msg("introSearch",pair(c.search));
 $("lookup").placeholder=pair(c.placeholder);
 msg("source-title",pair(c.sourceTitle));msg("source",pair(c.source));
 msg("limits",pair(c.limits));msg("rights",pair(c.rights));
 link($("docs"),c.docs[Number(en)],t("使用手册 ↗","User guide ↗"));
 link($("maintain"),c.maintain,t("维护说明 ↗","Maintenance ↗"));
 $("assets").replaceChildren();
 for(const [name,url] of c.assets)link(add($("assets"),"a",name),url,name);
 for(const el of document.querySelectorAll("[data-label]")){
   el.setAttribute("aria-label",pair(el.dataset.label.split("|")));
 }
 if(typeof product==="function")product();
 find(false);
 document.body.dataset.ready="true";
}
let notification;
async function take(text){
 try{
   await navigator.clipboard.writeText(text);
   msg("notice",t("已复制","Copied"));
   $("notice").hidden=false;
   clearTimeout(notification);
   notification=setTimeout(()=>$("notice").hidden=true,2400);
 }catch{
   const manual=add(document.body,"dialog","","manual");
   const field=add(manual,"textarea",text);
   field.value=text;
   const done=add(manual,"button",t("完成","Done"));
   done.onclick=()=>manual.close();
   manual.onclose=()=>manual.remove();
   manual.showModal();field.focus();field.select();
 }
}
function chooseTask(id,scroll=true){
 $("lookup").value=id;find(true);sync();
 if(scroll)$("find").scrollIntoView();
}
for(const button of document.querySelectorAll("[data-task]"))button.onclick=()=>chooseTask(button.dataset.task);
for(const button of document.querySelectorAll("[data-prompt]"))button.onclick=()=>{
 const x=all.find(a=>a.id===button.dataset.prompt);
 if(!x)return;
 const command=c.drill?"node cli.mjs show "+x.id:x.command;
 const prev=mode;mode="question";
 const text=prompt(x,command);mode=prev;
 take(text);
};
$("lookup").oninput=()=>{find(true);sync()};
$("copy").onclick=()=>take($("example").textContent);
$("prompt-copy").onclick=()=>take($("prompt").textContent);
$("language").onclick=()=>{en=!en;render();sync()};
$("theme").onclick=()=>{dark=!dark;render();sync()};
render();
