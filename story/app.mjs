import { reelOrder, reelCase, reelShot } from './reels.mjs';
import { STORIES, DEFAULT_PJM, PJM_CHOICES, SOURCES, POLICY, OUTCOME, candidatesFor, caseLabel, metricsFor, briefing } from './evidence.mjs';

const movie = document.body.classList.contains('movie');
const el = id => document.getElementById(id);
const storyParam = new URLSearchParams(location.search).get('story');
const tokens = new URLSearchParams(location.hash.slice(1));
let resumedCase;
if (tokens.has('access_token')) {
  try {
    const saved = JSON.parse(localStorage.getItem('baaja_sign_in_case'));
    if (saved && Date.now() - saved.savedAt < 3600000 && Object.hasOwn(STORIES, saved.story)) resumedCase = saved;
  } catch {}
  localStorage.removeItem('baaja_sign_in_case');
}
const requestedStory = movie ? 'pjm' : resumedCase?.story ?? storyParam;
const story = Object.hasOwn(STORIES, requestedStory) ? requestedStory : 'pjm';
const config = STORIES[story];
const number = new Intl.NumberFormat('en-US', { maximumFractionDigits: 1 });
const whole = new Intl.NumberFormat('en-US', { maximumFractionDigits: 0 });
const money = value => value == null ? 'Unavailable' : '$' + whole.format(value) + '/kW';
const month = value => value == null ? 'Unavailable' : 'Month ' + whole.format(value);
const show = (id, visible) => { el(id).hidden = !visible; };
const put = (id, text) => { el(id).textContent = text; };
const create = (tag, text, className) => {
  const element = document.createElement(tag);
  if (text != null) element.textContent = text;
  if (className) element.className = className;
  return element;
};
const formatter = (value, unit) => Number.isFinite(value) ? number.format(value) + (unit === 'count' ? '' : ' ' + unit) : 'Unavailable';
let data;
let steps = 0;
let project;
let key = story === 'pjm' ? DEFAULT_PJM : 'reform';
let compare = candidatesFor(story, key)[0];
let metrics = new Set(config.metrics.slice(0, 3).map(x => x[0]));
let pending;
let proposal;
let turns = [];
let browserToken = '';
let accessInfo;
let localAvailability;
let activeCaseVersion = 0;
const filmChoices = {};
let filmStep = 0;
let filmFinished = false;
let filmPrevious = '';
let loginPending = false;

function setCover() {
  put('cover-tag', config.tag);
  const punctuation = config.title.endsWith('?') ? '?' : '.';
  const headline = punctuation === '?' ? config.title.slice(0, -1) : config.title;
  el('cover-title').replaceChildren(document.createTextNode(headline), create('span', punctuation));
  put('cover-lede', config.lede);
  put('cover-caption', config.caption);
  put('source-note', story === 'pjm'
    ? 'The story replays one model draw. Results include 100 paired runs for the PJM case. Published PJM postings and the national experiment are below the report.'
    : 'The story replays one model draw. The report compares experiment-level results. The ODD+D records the assumptions behind both.');
  show('pjm-source', story === 'pjm');
  document.title = config.title + ' · Baaja ABM';
  document.querySelector('[data-issue="' + story + '"]').setAttribute('aria-current', 'page');
}

function options() {
  const choices = data[story].projects;
  el('project').replaceChildren(...choices.map((item, i) => new Option(item.tech + ' · case ' + (i + 1), item.id)));
  project = choices.find(item => item.id === resumedCase?.project)
    ?? (story === 'pjm' ? choices.find(item => item.tech === 'Onshore wind') ?? choices[0] : choices[0]);
  if (resumedCase && Object.hasOwn(data[story].cases, resumedCase.key)) {
    key = resumedCase.key;
    const alternatives = candidatesFor(story, key);
    compare = alternatives.includes(resumedCase.compare) ? resumedCase.compare : alternatives[0];
    const selectedMetrics = config.metrics.filter(([id]) => resumedCase.metrics?.includes(id));
    if (selectedMetrics.length) metrics = new Set(selectedMetrics.map(([id]) => id));
  }
  el('project').value = project.id;
  const choiceWrap = el('choices');
  if (story === 'pjm') {
    const [source, choice] = key.split(':');
    const [cost='first', signing='now'] = choice === 'baseline' ? [] : choice.split('-');
    choiceWrap.replaceChildren(
      radios('Cost evidence', 'source', [['pjm', SOURCES.pjm], ['spp', SOURCES.spp]], source),
      radios('Policy design', 'design', [['scenario', 'Single decision point'], ['baseline', 'Current process']], choice === 'baseline' ? 'baseline' : 'scenario'),
      radios('Cost the developer sees at commitment', 'disclose', [['first', 'First estimate'], ['revised', 'Revised cost']], cost),
      radios('When the agreement is signed', 'sign', [['now', 'At the first result'], ['later', 'At the current date']], signing)
    );
    readCase();
  } else {
    choiceWrap.replaceChildren(radios('Policy design', 'policy', Object.entries(config.options ?? POLICY), key));
  }
  for (const [id, label] of config.metrics) {
    const input = Object.assign(create('input'), {type:'checkbox',value:id,checked:metrics.has(id)});
    const field = create('label', null);
    field.append(input, document.createTextNode(label));
    el('metric-choices').append(field);
  }
}

function radios(label, name, values, active) {
  const fieldset = create('fieldset');
  const group = create('div', null, 'choice-group');
  fieldset.append(create('legend', label), group);
  for (const [value, title] of values) {
    const radio = Object.assign(create('input'), {type:'radio',name,value,checked:value===active});
    const label = create('label');
    label.append(radio, document.createTextNode(title));
    group.append(label);
  }
  return fieldset;
}

function readCase() {
  const selected = name => document.querySelector('[name="' + name + '"]:checked').value;
  if (story !== 'pjm') return selected('policy');
  const baseline = selected('design') === 'baseline';
  for (const input of document.querySelectorAll('[name="disclose"],[name="sign"]')) input.disabled = baseline;
  return selected('source') + ':' + (baseline ? 'baseline' : selected('disclose') + '-' + selected('sign'));
}

function lane(icons) {
  const figure = create('div', null, 'route');
  icons.forEach(([icon], i) => figure.append(create('b', icon, i === steps ? 'active' : i < steps ? 'past' : '')));
  return figure;
}

function lineAndFigures() {
  const p = project.paths[key];
  const decision = key.split(':')[1];
  if (steps === 0) return [`Your ${project.tech.toLowerCase()} project enters the model’s ${project.region} pipeline. Open the next panel to see the first result.`,
    [['Nameplate capacity', formatter(project.mw, 'MW')], ['Request enters', month(project.start)]]];
  if (story === 'pjm') {
    if (steps === 1) return [
      p.firstCost == null ? 'The project never reached a recorded study result in this route.' : 'The first study estimate lands. Your decision about what counts as sufficient evidence is in the case file.',
      [['First published estimate in the model', money(p.firstCost)], ['First result', month(p.queue)]]];
    if (steps === 2) return [
      decision === 'baseline' ? 'The current process allows a re-study. The modeled developer can leave at either recorded decision stage.'
        : decision.startsWith('revised') ? 'Under this reading the developer gets the modeled revised cost before making one binding decision.'
        : 'Under this reading the first estimate is the cost the developer must decide on.',
      [['Cost in this decision', money(decision.startsWith('first') ? p.firstCost : p.revisedCost)],
       ['Developer’s modeled value limit', money(p.value)], ['Agreement offered', month(p.agreementOffer)]]
    ];
  }
  if (story === 'permit') {
    if (steps === 1) return ['A federal review starts. The pathway in this model run determines which clock applies.',
      [['Review pathway', p.review ?? 'Unavailable'], ['Review starts', month(p.reviewStart)]]];
    if (steps === 2) return [p.reviewCut ? 'The modeled deadline cuts the review short. The cut records time alone.' : 'The model records no truncated review on this route.',
      [['Recorded decision', month(p.permitDecision)], ['Review time cut', formatter(p.reviewCut ?? 0, 'months')]]];
  }
  if (story === 'court') {
    if (steps === 1) return ['The federal decision creates a point at which a challenge can enter the model.',
      [['Review pathway', p.review ?? 'Unavailable'], ['Recorded decision', month(p.permitDecision)]]];
    if (steps === 2) return [p.sued ? 'A challenge appears on the project’s modeled docket.' : 'No lawsuit was recorded for this route.',
      [['Lawsuit', p.sued ? 'Filed' : 'None'], ['Construction pause', p.paused ? 'Recorded' : 'None'],
       ['Approval vacated', p.vacated ? 'Yes' : 'No']]];
  }
  if (story === 'grid' && steps === 1) return [
    'Your grid study runs alongside the permit process. Watch whether the selected rule moves the grid date.',
    [['Grid ready', month(p.gridReady)], ['Federal permit clears', month(p.permitClear)]]
  ];
  if (story === 'grid' && steps === 2) return [
    'Construction can begin when both gates clear, provided the sponsor is still in.',
    [['Grid ready', month(p.gridReady)], ['Federal permit clears', month(p.permitClear)], ['Planned build gate', month(p.buildStart)]]
  ];
  if (story === 'certainty' && steps === 1) return [
    'The federal decision is on the books. A permitted project can still be halted before it opens.',
    [['Federal decision', month(p.permitDecision)], ['Permit clears', month(p.permitClear)]]
  ];
  if (story === 'certainty' && steps === 2) return [
    p.halted ? 'A simulated turnover triggers a work stoppage for this project.' : 'No work stoppage was drawn for this project on this route.',
    [['Work stopped', p.halted ? 'Yes' : 'No'], ['Final status', OUTCOME[p.stop]]]
  ];
  if (story === 'control' && steps === 1) return [
    'Your project has a market. The ownership estimates in the report come from the technology mix across many projects.',
    [['Region', project.region], ['Market group', ['West', 'Southeast'].includes(project.region) ? 'Non-ISO' : 'ISO']]
  ];
  if (story === 'control' && steps === 2) return [
    'Check whether faster study times move the grid date for your region.',
    [['Grid ready', month(p.gridReady)], ['Planned build gate', month(p.buildStart)]]
  ];
  if (story === 'supply' && steps === 1) return [
    'The grid gate affects which new plants can enter the future fleet.',
    [['Grid ready', month(p.gridReady)], ['Online', month(p.online)]]
  ];
  if (story === 'supply' && steps === 2) return [
    'At peak demand, the model credits technologies differently. The report uses the credited capacity of the full fleet.',
    [['Project nameplate', formatter(project.mw, 'MW')], ['Project contribution', p.stop === 'online' ? 'Counted in the fleet' : 'Outside the 2041 fleet']]
  ];
  const summary = [
    ...(story === 'pjm' ? [['Agreement signed', month(p.agreement)]] : [['Permit clears', month(p.permitClear)]]),
    ['Withdrawal recorded', month(p.gridWithdrawal)],
    ['Online month', month(p.online)]
  ];
  return [steps === 3 ? OUTCOME[p.stop] + '.' : OUTCOME[p.stop] + '. Compare this same project under another modeled choice below.', summary];
}

function render() {
  const title = config.chapters[steps][1];
  put('scene-number', 'PANEL ' + String(steps + 1).padStart(2, '0'));
  put('scene-title', title);
  put('project-badge', project.tech + ' · ' + project.region + ' · ' + formatter(project.mw, 'MW'));
  const [line, figures] = lineAndFigures();
  put('scene-line', line);
  put('rule-copy', config.rules[steps]);
  el('scene-picture').className = 'scene-picture' + (steps === 1 ? ' cool' : steps === 2 ? ' hot' : '');
  el('scene-picture').replaceChildren(create('strong', config.splash[steps], 'scene-splash'), lane(config.chapters));
  el('scene-figures').replaceChildren(...figures.map(([label,value]) => {
    const item = create('div');
    item.append(create('dt', label), create('dd', value));
    return item;
  }));
  for (const button of el('chapters').querySelectorAll('button')) {
    if (Number(button.dataset.step) === steps) button.setAttribute('aria-current', 'step');
    else button.removeAttribute('aria-current');
  }
  el('back').disabled = steps === 0;
  put('next', steps === 4 ? '↻ Read from the start' : steps === 3 ? 'See my report ↓' : 'Next panel →');
  show('results', steps === 4);
  if (steps === 4) renderResults();
}

function selectPanel(index, navigate = false) {
  steps = index;
  render();
  if (navigate) (steps === 4 ? el('results') : el('story')).scrollIntoView({block:'start'});
}

function startMovie() {
  put('cover-tag', 'Experiment 7 · PJM case');
  put('source-note', 'The pilot follows one project from a model draw. The report includes 100 paired runs for the PJM case and separate historical postings.');
  document.title = 'The Grid Queue · BAAJA';
  el('film-home').addEventListener('click', () => location.assign('/'));
  el('film-back').addEventListener('click', rewindMovie);
  if (resumedCase?.story === 'pjm' && resumedCase.film && Object.hasOwn(data.pjm.cases,resumedCase.key)) {
    const selected = data.pjm.projects.find(item=>item.id===resumedCase.project);
    if (selected) {
      Object.assign(filmChoices,resumedCase.film);
      project = selected;
      key = resumedCase.key;
      const alternatives = candidatesFor(story,key);
      compare = alternatives.includes(resumedCase.compare) ? resumedCase.compare : alternatives[0];
      const allowedMetrics = config.metrics.filter(([id])=>resumedCase.metrics?.includes(id)).map(([id])=>id);
      if (allowedMetrics.length) metrics = new Set(allowedMetrics);
      filmStep = reelOrder(filmChoices).length - 1;
      finishMovie();
      return;
    }
  }
  project = data.pjm.projects[0];
  renderMovie();
}

function rewindMovie() {
  if (filmFinished) {
    filmFinished = false;
    show('results',false);
    show('sources',false);
    show('story',true);
  } else if (filmStep > 0) {
    filmStep -= 1;
  } else {
    location.assign('/');
    return;
  }
  const order = reelOrder(filmChoices);
  for (const stage of order.slice(filmStep)) delete filmChoices[stage];
  filmPrevious = '';
  clearCaseChat();
  renderMovie(true);
}

function renderMovie(focus = false) {
  key = reelCase(filmChoices);
  if (filmChoices.project) project = data.pjm.projects.find(item=>item.id===filmChoices.project);
  const order = reelOrder(filmChoices);
  const stage = order[filmStep];
  const shot = reelShot(stage,{issue:data.pjm, config, choices:filmChoices, project, key, month, money, formatter});
  const screen = el('story');
  screen.dataset.scene = shot.scene;
  screen.dataset.frame = String(filmStep);
  put('previous',filmPrevious);
  show('previous',Boolean(filmPrevious));
  put('cover-title',shot.title);
  put('scene-line',shot.line);
  put('rule-copy',shot.note);
  el('scene-figures').replaceChildren(...(shot.figures ?? []).map(([label,value])=>{
    const cell = create('div');
    cell.append(create('dt',label),create('dd',value));
    return cell;
  }));
  const progress = el('film-progress');
  progress.max = order.length + 1;
  progress.value = filmStep + 1;
  screen.getAnimations?.({subtree:true}).forEach(animation=>animation.cancel());
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    el('film-copy').animate([{opacity:.2,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{duration:330,easing:'ease-out'});
    document.querySelector('.cinema-image').animate([
      {transform:filmStep % 2 ? 'scale(1.12) translateX(-1.2%)' : 'scale(1.06)'},
      {transform:filmStep % 2 ? 'scale(1.04)' : 'scale(1.13) translateX(-1.1%)'}
    ],{duration:9000,fill:'both',easing:'ease-out'});
  }
  renderInstrument(shot, stage, focus);
  window.scrollTo(0,0);
}

function renderInstrument(shot, stage, focus) {
  const instrument = el('cinema-instrument');
  instrument.dataset.instrument = shot.style;
  const title = create('label',shot.instrument,'instrument-title');
  title.htmlFor = 'film-choice';
  const slider = Object.assign(create('input'),{id:'film-choice',type:'range',min:0,max:100,value:shot.choices.length===1?0:50});
  slider.setAttribute('aria-describedby','film-instructions');
  const help = create('p', 'Slide to a marker and release. Keyboard: arrow keys, then Enter.', 'instrument-help');
  help.id = 'film-instructions';
  const dial = create('div',null,'instrument-dial');
  const ticks = create('div',null,'instrument-ticks');
  const marks = shot.choices.map((choice,i) => {
    const mark = create('div',null,'instrument-mark');
    const icon = create('b',choice.icon);
    icon.setAttribute('aria-hidden','true');
    mark.append(icon,create('span',choice.label));
    ticks.append(mark);
    return {...choice,element:mark,position:shot.choices.length === 1 ? 85 : (i+.5)*100/shot.choices.length};
  });
  const closest = () => marks.reduce((a,b)=>Math.abs(Number(slider.value)-a.position)<=Math.abs(Number(slider.value)-b.position)?a:b);
  const highlight = () => {
    const chosen = closest();
    for (const mark of marks) mark.element.classList.toggle('is-near',mark===chosen);
    slider.setAttribute('aria-valuetext', chosen.label);
  };
  const advance = () => {
    if (!slider.isConnected) return;
    const choice = closest();
    if (marks.length === 1 && Number(slider.value) < 50) return;
    filmChoices[stage] = choice.value;
    filmPrevious = choice.label;
    if (stage === 'report') {
      const ids = config.metrics.map(([id])=>id);
      metrics = new Set(choice.value==='all' ? ids : choice.value==='other' ? ids.slice(1) : ids.slice(0,1));
      finishMovie();
    } else {
      filmStep += 1;
      renderMovie(true);
    }
  };
  slider.addEventListener('input',highlight);
  slider.addEventListener('pointerup',advance);
  slider.addEventListener('keydown',event=>{
    if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      if (marks.length===1) slider.value = 85;
      advance();
      return;
    }
    const direction = ['ArrowRight','ArrowUp','End'].includes(event.key) ? 1 :
      ['ArrowLeft','ArrowDown','Home'].includes(event.key) ? -1 : 0;
    if (!direction) return;
    event.preventDefault();
    const position = Number(slider.value);
    const mark = direction>0 ? marks.find(item=>item.position>position+.75) : marks.findLast(item=>item.position<position-.75);
    if (mark) slider.value = Math.round(mark.position);
    highlight();
  });
  const markerRail = create('div',null,'instrument-markers');
  markerRail.setAttribute('aria-hidden','true');
  for (const mark of marks) {
    const tick = create('i');
    tick.style.left = mark.position + '%';
    markerRail.append(tick);
  }
  dial.append(ticks,markerRail,slider);
  instrument.replaceChildren(title,dial,help);
  highlight();
  show('cinema-instrument',true);
  if (focus) slider.focus({preventScroll:true});
}

function finishMovie() {
  filmFinished = true;
  compare = candidatesFor(story,key).includes(compare) ? compare : candidatesFor(story,key)[0];
  const progress = el('film-progress');
  progress.value = progress.max;
  show('story',false);
  show('results',true);
  show('sources',true);
  renderResults();
  el('results-title').tabIndex = -1;
  el('results-title').focus({preventScroll:true});
  window.scrollTo(0,0);
}

function renderResults() {
  el('compare-case').replaceChildren(...candidatesFor(story, key).map(value => new Option(caseLabel(story, value), value)));
  el('compare-case').value = compare;
  const dossier = briefing(data, story, project.id, key, compare, [...metrics]);
  put('comparison-lede', 'The same project under two sets of rules.');
  el('outcome-strip').replaceChildren(...[['Your choice', dossier.selected], ['Comparison', dossier.comparison]].map(([label, route]) => {
    const card = create('div', null, 'outcome-stamp' + (route.path.stop === 'online' ? ' online' : ''));
    card.append(create('span',label),create('strong',route.outcome));
    if (route.path.online != null) card.append(create('span',month(route.path.online)));
    return card;
  }));
  const result = create('div');
  const d = data[story], a = metricsFor(story,d.cases[key]), b = metricsFor(story,d.cases[compare]);
  const [headline,,unit] = config.metrics.find(([id]) => metrics.has(id));
  if ([a[headline], b[headline]].every(value => Number.isFinite(value) && value >= 0)) {
    const bars = create('div',null,'bars');
    const scale = Math.max(a[headline], b[headline], 1);
    for (const [name,value] of [['Your choice',a[headline]],['Comparison',b[headline]]]) {
      const row = create('div',null,'bar'), track = create('div',null,'bar-track'), fill=create('i');
      fill.style.width = (value / scale * 100) + '%'; track.setAttribute('aria-hidden','true');
      track.append(fill);row.append(create('span',name),track,create('strong',formatter(value,unit))); bars.append(row);
    }
    result.append(bars);
  }
  const table = create('table');
  const head = create('thead'), hr = create('tr');
  for (const [i,label] of ['Metric','Your choice','Comparison'].entries()) hr.append(create('th',label,i?'num':undefined));
  head.append(hr); table.append(head);
  const rows = create('tbody');
  for (const row of dossier.metrics) {
    const tr=create('tr');tr.append(create('th',row.label),create('td',formatter(row.selected,row.unit),'num'),create('td',formatter(row.comparison,row.unit),'num')); rows.append(tr);
  }
  table.append(rows);
  result.append(table);
  if (story === 'pjm' && metrics.has('online')) {
    const delta = dossier.onlineDelta;
    result.append(create('p',`Your policy’s change from current process averaged ${number.format(delta.mean)} GW across ${dossier.pairedRuns} paired runs (5th to 95th percentile ${number.format(delta.p5)} to ${number.format(delta.p95)} GW).`,'status'));
  }
  el('comparison-figure').replaceChildren(result);
  put('guide', config.guide);
  show('observed', story === 'pjm');
  if (story === 'pjm') observed();
}

function observed() {
  const record=data.pjm.observed;
  const storyLead=create('p','PJM’s Phase I cohort contained 306 requests and 62.6 GW. A request that left stays in the cohort denominator. Its later cost is missing.');
  const table=create('table'), head=create('thead'), hr=create('tr'), rows=create('tbody');
  ['Posting','Date','Capacity leaving by next posting','AE1-114 estimate'].forEach(label=>hr.append(create('th',label)));
  head.append(hr);table.append(head);
  record.meta.postings.forEach((p,i) => {
    const example=record.panel['AE1-114']['cost_'+p.key], exited=record.stages[i]?.mw_left;
    const r=create('tr');r.append(create('th',p.name),create('td',p.released),
      create('td',exited==null ? 'Last posting' : formatter(exited / 1000,'GW')),
      create('td',example==null ? 'Missing' : '$'+number.format(example / 1e6)+' million'));rows.append(r);
  });
  table.append(rows);
  const national = create('div');
  national.append(create('h3','Zoom out to Experiment 7'),create('p','Nationwide change in new capacity online by 2041 under three readings, assuming every covered grid operator changes its process.'));
  const nationalTable = create('table');
  const nationalHead = nationalTable.createTHead().insertRow();
  for (const label of ['Model rule', 'Mean change', '5th to 95th percentile']) nationalHead.append(create('th',label));
  const nationalBody = nationalTable.createTBody();
  for (const {label, mean, p5, p95} of data.pjm.national) {
    const row = nationalBody.insertRow();
    row.append(create('th',label),create('td',formatter(mean,'GW')),create('td',formatter(p5,'GW') + ' to ' + formatter(p95,'GW')));
  }
  national.append(nationalTable);
  el('observed').replaceChildren(create('h3','What PJM posted'),storyLead,table,national);
}

function download() {
  const dossier=briefing(data,story,project.id,key,compare,[...metrics]);
  const cell = content => '"' + String(content ?? '').replaceAll('"','""') + '"';
  const rows = [['Baaja ABM',dossier.story],['Project',project.tech,project.mw,project.region],['Your route',dossier.selected.name,dossier.selected.outcome],
    ['Comparison',dossier.comparison.name,dossier.comparison.outcome],['Metric','Unit','Your choice','Comparison'],
    ...dossier.metrics.map(item => [item.label,item.unit,item.selected,item.comparison]),
    [],['Model rules illustrated'],...dossier.assumptions.map(rule => [rule])];
  const url=URL.createObjectURL(new Blob([rows.map(row=>row.map(cell).join(',')).join('\r\n')+'\r\n'],{type:'text/csv'}));
  const link=create('a');link.href=url;link.download='baaja-'+project.id+'-report.csv';link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
}

function addTurn(role, text) {
  const li=create('li');li.append(create('strong',role==='user'?'You':'Investigator'),document.createTextNode(text));
  el('conversation').append(li);
  turns=[...turns,{role,text}].slice(-3);
}

async function api(path, body) {
  const response=await fetch('/api/'+path,{method:'POST',headers:{'Content-Type':'application/json',
    ...(browserToken&&{Authorization:'Bearer '+browserToken})},body:JSON.stringify(body),signal:AbortSignal.timeout(35000)});
  const result=await response.json().catch(()=>({error:'The investigator is unavailable.'}));
  if (!response.ok) throw Object.assign(new Error(result.error),{status:response.status});
  return result;
}

async function ai(mode, question='') {
  if (pending) return;
  if (!accessInfo?.enabled) {
    put('ai-status','The investigator is unavailable. You can still change the comparison and download your report.');
    return;
  }
  const local = !accessInfo.hostedModel;
  if (local && (!localAvailability || localAvailability === 'unavailable')) {
    put('ai-status','The AI investigator uses Chrome’s on-device model where supported. You can still investigate both routes using the evidence.');
    return;
  }
  if (!browserToken) {
    show('login-form',true);
    put('ai-status','Sign in to use your five daily AI requests.');
    el('email').focus();
    return;
  }
  pending=true;
  const version=activeCaseVersion;
  put('ai-status','Checking the selected evidence…');
  let localSession;
  try {
    if (local) localSession = await LanguageModel.create({
      monitor(download) {
        download.addEventListener('downloadprogress', event => {
          if (version === activeCaseVersion && event.loaded < 1) {
            put('ai-status','Downloading the browser’s model · ' + Math.round(event.loaded * 100) + '%');
          }
        });
      }
    });
    if (version !== activeCaseVersion) return;
    put('ai-status','Checking the selected evidence…');
    const result=await api('investigator',{mode,question,story,case:key,compare,project:project.id,metrics:[...metrics],recent:turns,local});
    if (result.remaining!=null) put('quota',result.remaining + ' AI requests left today');
    if (version !== activeCaseVersion) return;
    if (result.local && localSession) {
      const properties = {text:{type:'string'}};
      if (result.proposals) properties.comparison = {type:'string',enum:result.proposals.map(item=>item.caseId)};
      const schema = {type:'object',properties,required:Object.keys(properties),additionalProperties:false};
      const output = JSON.parse(await localSession.prompt(
        result.local.instruction + '\n\n' + JSON.stringify(result.local.contextual),
        {responseConstraint:schema,signal:AbortSignal.timeout(45000)}
      ));
      if (typeof output.text !== 'string' || !output.text.trim() || output.text.length > 1800) throw Error('The investigator returned an unreadable answer.');
      result.text = output.text;
      if (result.proposals) {
        result.proposal = result.proposals.find(item=>item.caseId===output.comparison);
        if (!result.proposal) throw Error('The investigator suggested an unavailable comparison.');
      }
    }
    if (version !== activeCaseVersion) return;
    if (mode === 'chat') addTurn('user',question);
    if (result.text) addTurn('assistant',result.text);
    if (result.proposal) {
      proposal=result.proposal;
      put('proposal-text',result.proposal.label);
      show('proposal',true);
    }
    put('ai-status','');
  } catch(error) {
    if(error.status===401) {
      browserToken='';
      sessionStorage.removeItem('baaja_access');
      show('login-form',true);
    }
    if (version === activeCaseVersion) put('ai-status',error.status ? error.message : local ? 'The on-device investigator could not answer. Try again after the model finishes starting.' : error.message);
  } finally { localSession?.destroy(); pending=false; }
}

function clearCaseChat() {
  activeCaseVersion+=1;
  turns=[];
  proposal=undefined;
  show('proposal',false);
  el('conversation').replaceChildren();
  put('ai-status','');
}

function attach() {
  el('project').addEventListener('change',()=>{project=data[story].projects.find(x=>x.id===el('project').value);clearCaseChat();render();});
  el('choices').addEventListener('change',()=>{key=readCase();compare=candidatesFor(story,key)[0];clearCaseChat();render();});
  el('metrics').addEventListener('change',event=>{
    const input=event.target;
    if(input.checked)metrics.add(input.value);
    else if(metrics.size>1)metrics.delete(input.value);
    else input.checked=true;
    render();
  });
  for (const [i,[icon,title]] of config.chapters.entries()) {
    const button=Object.assign(create('button'),{type:'button'});
    button.dataset.step=i;
    const emblem=create('b',icon);emblem.setAttribute('aria-hidden','true');
    button.append(emblem,document.createTextNode(title));
    button.addEventListener('click',()=>selectPanel(i,true));
    el('chapters').append(button);
  }
  el('next').addEventListener('click',()=>selectPanel((steps+1)%5,true));
  el('back').addEventListener('click',()=>selectPanel(steps-1,true));
}
function attachReport() {
  el('compare-case').addEventListener('change',()=>{compare=el('compare-case').value;clearCaseChat();renderResults();});
  el('download').addEventListener('click',event=>{event.preventDefault();download();});
  for(const button of document.querySelectorAll('[data-ai]'))button.addEventListener('click',event=>{event.preventDefault();ai(button.dataset.ai);});
  el('ask-form').addEventListener('submit',event=>{event.preventDefault();const question=el('question').value.trim();if(question)ai('chat',question);});
  el('login-form').addEventListener('submit',async event=>{
    event.preventDefault();
    if (loginPending) return;
    loginPending = true;
    const button=event.submitter;
    if (button) button.disabled=true;
    try {
      localStorage.setItem('baaja_sign_in_case',JSON.stringify({savedAt:Date.now(),story,key,compare,project:project.id,metrics:[...metrics],...(movie&&{film:filmChoices})}));
      await api('login',{email:el('email').value.trim(),movie});
      put('ai-status','Check your email for the sign-in link.');
    }catch(error){put('ai-status',error.message);}
    finally{loginPending=false;if(button)button.disabled=false;}
  });
  el('approve').addEventListener('click',async event=>{
    event.preventDefault();
    if(!proposal||pending)return;
    pending=true;
    el('approve').disabled=true;
    try{
      const {caseId}=await api('investigator',{mode:'approve',token:proposal.token});
      if(!candidatesFor(story,key).includes(caseId))throw Error('This proposal belongs to an earlier case.');
      compare=caseId;proposal=undefined;show('proposal',false);renderResults();
      put('ai-status','Comparison approved and recorded.');
    }catch(error){put('ai-status',error.message);}
    finally {pending=false;el('approve').disabled=false;}
  });
  el('reject').addEventListener('click',event=>{event.preventDefault();proposal=undefined;show('proposal',false);put('ai-status','Proposal rejected.');});
}

async function start() {
  if (!movie) setCover();
  if (tokens.has('access_token')) {
    browserToken=tokens.get('access_token');
    sessionStorage.setItem('baaja_access',browserToken);
    history.replaceState(null,'',location.pathname+'?story='+story+'#story');
  }else browserToken=sessionStorage.getItem('baaja_access')||'';
  const response=await fetch('/cases.json');
  if(!response.ok)throw Error('The model’s case files could not be loaded.');
  data=await response.json();
  attachReport();
  if (movie) startMovie();
  else {
    options();attach();render();
    if(tokens.has('access_token'))selectPanel(4,true);
  }
  put('load-status','');
  try {
    accessInfo = await api('configuration',{});
    if (accessInfo.enabled && !accessInfo.hostedModel) {
      localAvailability = await globalThis.LanguageModel?.availability().catch(()=>'unavailable');
    }
  } catch {
    accessInfo = { enabled:false };
  }
  if (!accessInfo.enabled) put('ai-status','The investigator is offline. You can still compare routes and download the figures.');
  else if (!accessInfo.hostedModel && (!localAvailability || localAvailability === 'unavailable')) {
    put('ai-status','The AI investigator uses Chrome’s on-device model where supported.');
  }
}
start().catch(error=>put('load-status',error.message));
