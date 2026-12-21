import * as pjmReel from './reels.mjs';
import * as permitReel from './permit-reel.mjs';
import * as courtReel from './court-reel.mjs';
import * as gridReel from './grid-reel.mjs';
import * as certaintyReel from './certainty-reel.mjs';
import * as controlReel from './control-reel.mjs';
import * as supplyReel from './supply-reel.mjs';
import { STORIES, DEFAULT_PJM, PJM_CHOICES, SOURCES, POLICY, OUTCOME, candidatesFor, caseLabel, metricsFor, briefing, lastGridGate } from './evidence.mjs';

const movie = document.body.classList.contains('movie');
const el = id => document.getElementById(id);
const storyParam = new URLSearchParams(location.search).get('story');
if (new URLSearchParams(location.hash.slice(1)).has('access_token')) {
  history.replaceState(null,'',location.pathname + location.search);
}
const movieReels = {pjm:pjmReel, permit:permitReel, court:courtReel, grid:gridReel, certainty:certaintyReel, control:controlReel, supply:supplyReel};
const availableStories = movie ? movieReels : STORIES;
const story = Object.hasOwn(availableStories, storyParam) ? storyParam : 'pjm';
const reel = movieReels[story];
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
let accessInfo;
let localAvailability;
let activeCaseVersion = 0;
const filmChoices = {};
let filmStep = 0;
let filmFinished = false;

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
  project = story === 'pjm' ? choices.find(item => item.tech === 'Onshore wind') ?? choices[0] : choices[0];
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
  el('story').dataset.story = story;
  put('cover-tag', config.tag);
  const sourceNotes = {
    pjm:'The pilot follows one project from a model draw. The report includes 100 paired runs for the PJM case and separate historical postings.',
    permit:'The story follows one simulated project. The report compares Experiment 1 under current law and the modeled BAAJA permitting package.',
    court:'The story follows one paired model draw. The report compares Experiment 2 under current law and the modeled federal court provisions (Secs. 1110 and 2201).',
    grid:'The story follows one paired model draw. The report compares national Experiment 3 results. The 10% reduction in covered study time is a model assumption.',
    certainty:'The story follows one paired model draw. Experiment 4 compares BAAJA with and without the modeled protection in Sec. 1401 under the same simulated political paths.',
    control:'The story follows one paired model draw. Experiment 5 reports capacity by market and separately estimates ownership using EIA-860 technology shares.',
    supply:'The story follows one paired model draw. Experiment 6 adds new capacity to the fleet, subtracts retirements, and compares 2041 peak supply with each region’s reserve target.'
  };
  put('source-note', sourceNotes[story]);
  show('pjm-source',story === 'pjm');
  document.title = config.title + ' · BAAJA';
  const portrait = matchMedia('(max-aspect-ratio: 6/5)').matches ? '-portrait' : '';
  const artwork = {
    pjm:['pjm-envelopes' + portrait, 'pjm-office' + portrait],
    permit:['permit-review' + portrait, 'permit-gates' + portrait],
    court:['court-rulebooks' + portrait, 'court-chamber'],
    grid:['grid-levers' + portrait, 'grid-connections' + portrait],
    certainty:['halt-stamps' + portrait],
    control:['pjm-envelopes' + portrait, 'control-ledgers' + portrait],
    supply:['pjm-envelopes' + portrait, 'supply-meters' + portrait]
  }[story];
  for (const asset of artwork) {
    const link = Object.assign(create('link'), {rel:'prefetch', as:'image',href:'/assets/' + asset + '.jpg'});
    document.head.append(link);
  }
  el('film-home').addEventListener('click', () => location.assign('/'));
  el('film-back').addEventListener('click', rewindMovie);
  project = data[story].projects[0];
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
  const order = reel.reelOrder(filmChoices);
  for (const stage of order.slice(filmStep)) delete filmChoices[stage];
  clearCaseChat();
  renderMovie(true);
}

function renderMovie(focus = false) {
  key = reel.reelCase(filmChoices);
  if (filmChoices.project) project = data[story].projects.find(item=>item.id===filmChoices.project);
  const order = reel.reelOrder(filmChoices);
  const stage = order[filmStep];
  const shot = reel.reelShot(stage,{issue:data[story], config, choices:filmChoices, project, key, month, money, formatter});
  const screen = el('story');
  screen.dataset.scene = shot.scene;
  screen.dataset.frame = stage;
  put('film-location',shot.place);
  put('film-prompt',shot.prompt);
  put('cover-title',shot.title);
  put('scene-line',shot.line);
  put('rule-copy',shot.note ?? '');
  show('rule-copy',Boolean(shot.note));
  el('scene-figures').replaceChildren(...(shot.figures ?? []).map(([label,value])=>{
    const cell = create('div');
    cell.append(create('dt',label),create('dd',value));
    return cell;
  }));
  const progress = el('film-progress');
  progress.max = order.length + 1;
  progress.value = filmStep + 1;
  const strip = el('film-strip');
  strip.getAnimations?.().forEach(animation=>animation.cancel());
  if (focus && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    strip.animate([
      {opacity:.5}, {opacity:1}
    ],{duration:230,easing:'ease-out'});
  }
  renderObjects(shot, stage);
  window.scrollTo(0,0);
  if (focus) el('cover-title').focus({preventScroll:true});
}

function renderObjects(shot, stage) {
  const objects = el('film-objects');
  objects.setAttribute('aria-label', shot.prompt);
  const links = [];
  objects.dataset.count = String(shot.choices.length);

  for (const choice of shot.choices) {
    const link = create('a',null,'film-object');
    link.href = '#cover-title';
    link.dataset.prop = choice.kind;
    const caption = create('span',null,'film-object-caption');
    if (shot.choices.length === 1 && choice.mark) {
      const stamp = create('span',choice.mark,'film-object-stamp');
      stamp.setAttribute('aria-hidden','true');
      caption.append(stamp);
    }
    const label = create('strong',choice.label,'film-object-label');
    const detail = create('span',choice.detail,'film-object-detail');
    label.id = 'prop-label-' + choice.value;
    detail.id = 'prop-detail-' + choice.value;
    link.setAttribute('aria-labelledby',label.id);
    if (choice.detail) link.setAttribute('aria-describedby',detail.id);
    caption.append(label,detail);
    link.append(caption);
    links.push(link);

    link.addEventListener('click',event=>{
      if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
      event.preventDefault();
      if (!link.isConnected) return;
      filmChoices[stage] = choice.value;
      if (stage === 'report') {
        const ids = config.metrics.map(([id])=>id);
        metrics = new Set(choice.metrics ?? (choice.value==='all' ? ids : choice.value==='other' ? ids.slice(1) : ids.slice(0,1)));
        finishMovie();
      } else {
        filmStep += 1;
        renderMovie(true);
      }
    });
  }

  objects.replaceChildren(...links);
  show('film-objects',true);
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
  const projectEvidence = compareProject(dossier);
  put('comparison-lede', 'The same project under two sets of rules.');
  el('outcome-strip').replaceChildren(...[['Your choice', dossier.selected], ['Comparison', dossier.comparison]].map(([label, route]) => {
    const card = create('div', null, 'outcome-stamp' + (route.path.stop === 'online' ? ' online' : ''));
    card.append(create('span',label));
    if (projectEvidence && story !== 'court') card.append(create('span',route.name));
    card.append(create('strong',route.outcome));
    if (route.path.online != null) card.append(create('span',month(route.path.online)));
    return card;
  }));
  const result = create('div');
  if (projectEvidence) {
    const timeline = create('table',null,'project-comparison');
    timeline.createCaption().textContent = projectEvidence.title;
    const headings = timeline.createTHead().insertRow();
    for (const label of ['Event','Your choice','Comparison']) {
      const cell = create('th',label);
      cell.scope = 'col';
      headings.append(cell);
    }
    const events = timeline.createTBody();
    for (const [label,selected,comparison] of projectEvidence.rows) {
      const heading = create('th',label);
      heading.scope = 'row';
      events.insertRow().append(heading,create('td',selected),create('td',comparison));
    }
    result.append(timeline,create('h4','Across the simulation'));
  }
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

function compareProject({project,selected,comparison}) {
  if (story === 'court') return {
    title:'This project’s docket',
    rows:[['Federal lawsuit','sued'],['Court ordered a pause','paused'],['Approval set aside','vacated']]
      .map(([label,event])=>[label,selected.path[event] ? 'Yes' : 'No',comparison.path[event] ? 'Yes' : 'No'])
  };
  if (story === 'certainty') return {
    title:'This project’s permit record',
    rows:[
      ['Federal permit clears',month(selected.path.permitClear),month(comparison.path.permitClear)],
      ['Executive halt',selected.path.halted ? 'Yes' : 'No',comparison.path.halted ? 'Yes' : 'No'],
      ['Starts supplying power',month(selected.path.online),month(comparison.path.online)]
    ]
  };
  const duration = date => date == null ? 'Unavailable' : formatter(date - project.start,'months');
  if (story === 'control') {
    const studyCut = route => route.id === 'reform' && project.studyCutCovered ? '15%' : '0%';
    return {
      title:'This project’s market record',
      rows:[
        ['Market group',project.market,project.market],
        ['Assumed study-time cut',studyCut(selected),studyCut(comparison)],
        ['Grid ready after request',duration(selected.path.gridReady),duration(comparison.path.gridReady)]
      ]
    };
  }
  if (story === 'supply') {
    const percent = share => Number.isFinite(share) ? formatter(share * 100,'count') + '%' : 'Unavailable';
    const capacity = formatter(project.mw,'MW');
    const target = percent(project.reserveTarget);
    return {
      title:'This project and its region in 2041',
      rows:[
        ['Project rated capacity',capacity,capacity],
        ['Project credited at peak',formatter(selected.path.peakCreditMW,'MW'),formatter(comparison.path.peakCreditMW,'MW')],
        ['Average regional reserve margin',percent(selected.path.regionalReserveMargin),percent(comparison.path.regionalReserveMargin)],
        ['Regional reserve target',target,target]
      ]
    };
  }
  if (story !== 'grid') return null;
  const gates = {grid:'Grid connection',permit:'Permit',both:'Both'};
  return {
    title:'This project’s timeline',
    rows:[
      ...[['Grid ready after request','gridReady'],['Permit clears after request','permitClear'],['Online after request','online']]
        .map(([label,field])=>[label,duration(selected.path[field]),duration(comparison.path[field])]),
      ['Last gate to clear',gates[lastGridGate(selected.path)] ?? 'Unavailable',gates[lastGridGate(comparison.path)] ?? 'Unavailable']
    ]
  };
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
  national.append(create('h3','Zoom out to Experiment 7'),create('p','Nationwide change in new capacity online by 2041 under four readings, assuming every covered grid operator changes its process. SPP, whose process is already consolidated, is found compliant in each.'));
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
  const projectEvidence=compareProject(dossier);
  const cell = content => '"' + String(content ?? '').replaceAll('"','""') + '"';
  const rows = [['Baaja ABM',dossier.story],['Project',project.tech,project.mw,project.region],['Your route',dossier.selected.name,dossier.selected.outcome],
    ['Comparison',dossier.comparison.name,dossier.comparison.outcome],['Metric','Unit','Your choice','Comparison'],
    ...dossier.metrics.map(item => [item.label,item.unit,item.selected,item.comparison]),
    ...(projectEvidence ? [[],[projectEvidence.title,'Your choice','Comparison'],...projectEvidence.rows] : []),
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
  const response=await fetch('/api/'+path,{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify(body),signal:AbortSignal.timeout(35000)});
  const result=await response.json().catch(()=>({error:'The investigator is unavailable.'}));
  if (!response.ok) throw Object.assign(new Error(result.error),{status:response.status,remaining:result.remaining});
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
  pending=true;
  const version=activeCaseVersion;
  put('ai-status','Checking the selected evidence…');
  let localSession;
  let usingBrowserModel = local;
  async function openBrowserModel() {
    return LanguageModel.create({
      monitor(download) {
        download.addEventListener('downloadprogress', event => {
          if (version === activeCaseVersion && event.loaded < 1) {
            put('ai-status','Downloading the browser’s model · ' + Math.round(event.loaded * 100) + '%');
          }
        });
      }
    });
  }
  try {
    if (local) localSession = await openBrowserModel();
    if (version !== activeCaseVersion) return;
    put('ai-status','Checking the selected evidence…');
    const result=await api('investigator',{mode,question,story,case:key,compare,project:project.id,
      metrics:[...metrics],recent:turns,local:local || localAvailability === 'available'});
    if (result.remaining!=null) put('quota',result.remaining + ' AI requests left today');
    if (version !== activeCaseVersion) return;
    if (result.local) {
      usingBrowserModel = true;
      put('ai-status','Reading the evidence with the browser’s model…');
      localSession ??= await openBrowserModel();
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
    if (error.remaining != null) put('quota',error.remaining + ' AI requests left today');
    if (version === activeCaseVersion) put('ai-status',error.status ? error.message : usingBrowserModel ? 'The browser’s model could not answer. You can still compare both routes in the evidence.' : error.message);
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
  if (!movie && storyParam !== 'pjm' && Object.hasOwn(movieReels,storyParam)) {
    location.replace('/movie?story=' + storyParam);
    return;
  }
  if (!movie) setCover();
  const response=await fetch('/cases.json');
  if(!response.ok)throw Error('The model’s case files could not be loaded.');
  data=await response.json();
  attachReport();
  if (movie) startMovie();
  else {
    options();attach();render();
  }
  put('load-status','');
  try {
    accessInfo = await api('configuration',{});
    if (accessInfo.enabled) {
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
