import { DEFAULT_PJM, SOURCES } from './evidence.mjs';

const binary = (left, right) => [left, right].map(([value, label, icon]) => ({value, label, icon}));
const projectIcons = {Solar:'☼', 'Onshore wind':'✣', 'Offshore wind':'≋', Gas:'♨', Storage:'▥'};

export function reelOrder(choices) {
  if (choices.design === 'baseline') return ['intro', 'project', 'evidence', 'design', 'report'];
  return ['intro', 'project', 'evidence', 'design', 'disclose', 'sign', 'report'];
}

export function reelCase(choices) {
  if (!choices.evidence) return DEFAULT_PJM;
  return choices.evidence + ':' + (choices.design === 'baseline'
    ? 'baseline' : (choices.disclose || 'first') + '-' + (choices.sign || 'now'));
}

export function reelShot(stage, context) {
  const {issue, config, choices, project, key, month, money, formatter} = context;
  const path = project.paths[key];
  const figures = items => items.filter(([,value]) => value != null && value !== 'Unavailable');
  const chapter = 'Experiment 7 · PJM case';
  if (stage === 'intro') {
    return {
      title:config.title, chapter, scene:'field',
      line:'A wind or solar farm can only sell power once it connects to the grid. PJM, the regional grid operator, studies which upgrades are needed and gives the developer a cost estimate. That estimate can change as other projects leave the line.',
      note:'Follow one project from application to its final outcome. You’ll decide which price the developer sees before committing to pay.',
      instrument:'Start the reel', style:'reel',
      choices:[{value:'begin',label:'Enter the queue',icon:'ϟ'}]
    };
  }
  if (stage === 'project') {
    return {
      title:'Pick a project', line:'Three developers have filed projects. Choose whose application you want to follow.', note:config.rules[0], chapter, scene:'field',
      instrument:'Project reel', style:'reel',
      choices:issue.projects.map(p => ({value:p.id,label:p.tech,icon:projectIcons[p.tech] ?? '⌁'}))
    };
  }
  if (stage === 'evidence') {
    return {
      title:'Two envelopes', line:'You’ve filed your request. Which records should the model use when it needs to redraw a grid-upgrade cost?',
      note:'Choose whether cost revisions come from PJM’s pooled requests or from projects that survived long enough for a later estimate in SPP.',
      scene:'control', instrument:'Cost evidence', style:'reel',
      figures:[['Project',project.tech],['Region',project.region]],
      choices:binary(['pjm',SOURCES.pjm,'▤'],['spp',SOURCES.spp,'▧'])
    };
  }
  if (stage === 'design') {
    return {
      title:'One decision or two?', line:'The study team has sent its first estimate. Set the rule that tells the developer when their commitment becomes binding.',
      note:config.rules[1], scene:'control', instrument:'Commitment rule', style:'stamp',
      figures:figures([['First estimate',money(path.firstCost)],['Developer’s cost limit',money(path.value)]]),
      choices:binary(['baseline','Current process','Ⅱ'],['scenario','Single decision','Ⅰ'])
    };
  }
  if (stage === 'disclose') {
    return {
      title:'Open an estimate', line:'Other projects can leave the queue. Their exits can change what your developer is asked to pay.',
      note:config.rules[2], scene:'face', instrument:'Cost shown at commitment', style:'reel',
      figures:figures([['First estimate',money(path.firstCost)],['Developer’s cost limit',money(path.value)]]),
      choices:binary(['first','First estimate','▤'],['revised','Revised cost','≋'])
    };
  }
  if (stage === 'sign') {
    const cost = choices.disclose === 'revised' ? path.revisedCost : path.firstCost;
    const aboveLimit = cost != null && path.value != null && cost > path.value;
    return {
      title:'The agreement', line: aboveLimit
        ? 'The chosen estimate is above the developer’s modeled limit. Set when signing would take place.'
        : 'Set when the agreement would be signed. Your timing determines how long this route stays in the queue.',
      note:'The first-result date and the agreement date are separate from the cost the developer sees. This lets you test each change on its own.',
      scene:'face', instrument:'Signing date', style:'clock',
      figures:figures([['Cost disclosed',money(cost)],['Developer’s cost limit',money(path.value)],['First result',month(path.queue)]]),
      choices:binary(['now','At the first result','◴'],['later','At the current date','◷'])
    };
  }
  const endings = {
    online:'The project comes online', withdrawn_first:'The project leaves the queue', withdrawn_agreement:'The agreement falls through',
    withdrawn:'The sponsor walks away', stopped:'Work stops', after_horizon:'Still waiting in 2041'
  };
  let line = path.online != null
    ? project.tech + ' in ' + project.region + ' is online by ' + month(path.online).toLowerCase() + ' of the simulation.'
    : project.tech + ' in ' + project.region + ' ends this modeled route before coming online.';
  if (path.halted) line += ' The crew also hit a work stoppage along the way.';
  return {
    title:endings[path.stop], line, note:config.rules[3], scene:'ending', instrument:'What goes in your report?', style:'report',
    figures:figures([['Agreement signed',month(path.agreement)],['Withdrawal',month(path.gridWithdrawal)]]),
    choices:config.metrics.length > 1
      ? [...binary(['headline',config.metrics[0][1],'▥'],['all','All model figures','▤']), {value:'other',label:'Supporting figures',icon:'≋'}]
      : [{value:'all',label:'Capacity hit by a halt',icon:'▤'}],
  };
}
