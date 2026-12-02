import { DEFAULT_PJM } from './evidence.mjs';

const prop = (value, label, kind, detail, mark) => ({value, label, kind, detail, mark});
const projectMarks = {Solar:'☼', 'Onshore wind':'✣', 'Offshore wind':'≋', Gas:'♨', Storage:'▥'};

export function reelOrder(choices) {
  const opening = ['intro', 'project', 'evidence', 'design'];
  return choices.design === 'baseline'
    ? [...opening, 'collection', 'report']
    : [...opening, 'disclose', 'sign', 'decision', 'report'];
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

  if (stage === 'intro') return {
    title:config.title, place:'At the site', scene:'field',
    line:'You can build a wind or solar farm, but you need a way to send its power onto the grid. PJM, the grid operator, can ask you to pay for upgrades before it connects you.',
    note:'You send in an application. So does everyone else. If some of those projects drop out, your bill can change.',
    prompt:'Open the work order',
    choices:[prop('begin','Enter the queue','folder','PJM interconnection application','ϟ')]
  };

  if (stage === 'project') return {
    title:'Three files on the desk', place:'The intake office', scene:'control',
    line:'Three applications arrive on the same desk. PJM will study what each project needs before it can connect.',
    prompt:'Pick up a project folder',
    choices:issue.projects.map(item => prop(item.id,item.tech,'folder',formatter(item.mw,'MW') + ' · ' + item.region,projectMarks[item.tech] ?? '⌁'))
  };

  if (stage === 'evidence') return {
    title:'Two envelopes from the archive', place:'The study office', scene:'control',
    line:'The engineer pulls up a chair. “Bills have changed before. Which files should we use to see how?”',
    note:'When a project leaves before the next study, the later bill can be missing from its folder.',
    prompt:'Open an envelope of past bills',
    choices:[
      prop('pjm','PJM project files','archive','Includes records for projects that left the queue. Later bills can be missing.','PJM'),
      prop('spp','SPP projects that stayed','archive','Uses projects in another grid region that stayed long enough to get a later bill.','SPP'),
    ]
  };

  if (stage === 'design') return {
    title:'How many times do you decide?', place:'The study office', scene:'control',
    line:'Your application reaches the study desk. The office can keep your file open while the engineers update the bill, or ask you to make one binding decision.',
    prompt:'Follow the desks or pick up the signed sheet',
    choices:[
      prop('baseline','Ongoing collection','desks','The office keeps updating the bill. The developer can walk away at either decision.'),
      prop('scenario','Single decision','check','One bill goes to the developer for one binding yes or no.'),
    ]
  };

  if (stage === 'collection') return {
    title:'The first bill arrives', place:'Ongoing collection', scene:'control',
    line:path.stop === 'withdrawn_first'
      ? 'The first estimate is above what the developer can pay. The folder stops here.'
      : 'The first estimate goes in the folder. Projects that stay in the queue can receive a revised bill.',
    note:'As other projects leave, the engineers can recalculate who pays for which upgrades.',
    prompt:'Follow the file',
    figures:figures([['First estimate',money(path.firstCost)],['Developer can pay up to',money(path.value)]]),
    choices:[prop('read','Check the project record','folder','Find out where the application ends up','▤')]
  };

  if (stage === 'disclose') return {
    title:'Two bills, one signature', place:'Single decision', scene:'face',
    line:'Some developers have left. The engineers can now redraw the bill for the projects still in line. Which bill should be on the desk when your developer has to decide?',
    prompt:'Open the envelope the developer will see',
    choices:[
      prop('first','First estimate','envelope','The first price PJM sends for this application.','1'),
      prop('revised','Revised cost','envelope','The bill after the engineers rerun the numbers.','2'),
    ]
  };

  if (stage === 'sign') return {
    title:'A date for the signature', place:'The agreement desk', scene:'face',
    line:'The envelope goes on the developer’s desk. The office needs a date on the agreement.',
    note:'Waiting can change whether the project is still in the queue when it’s time to sign.',
    prompt:'Put one date on the agreement',
    choices:[
      prop('now','Sign at the first result','calendar','Make the decision when the first study comes back.',path.queue == null ? 'FIRST' : month(path.queue).toUpperCase()),
      prop('later','Sign on the usual date','calendar','Keep the usual time between the first result and the agreement.','LATER'),
    ]
  };

  if (stage === 'decision') {
    const cost = choices.disclose === 'revised' ? path.revisedCost : path.firstCost;
    return {
      title:'The developer opens the bill', place:'The developer’s desk', scene:'face',
      line:cost == null || path.value == null
        ? 'The project file has no recorded price or spending limit at this point.'
        : 'The bill says ' + money(cost) + '. The developer can pay up to ' + money(path.value) + '.',
      prompt:'Find out what happens to the project',
      choices:[prop('read','Read the project record','folder','Follow the decision to its outcome','▤')]
    };
  }

  const endings = {
    online:'The project comes online', withdrawn_first:'The project leaves the queue', withdrawn_agreement:'The agreement falls through',
    withdrawn:'The developer walks away', stopped:'Work stops', after_horizon:'Still waiting in 2041'
  };
  let line = {
    online: project.tech + ' starts supplying power in ' + month(path.online).toLowerCase() + ' of this simulation.',
    withdrawn_first:'The estimate was above the developer’s limit. They left at the first decision.',
    withdrawn_agreement:'The project made it to the agreement stage. The developer left before signing.',
    withdrawn:'The developer left before the project came online.',
    stopped:'The simulation records this project stopping before it came online.',
    after_horizon:'The simulation ends in 2041 with the project still in progress.',
  }[path.stop];
  if (path.halted) line += ' The crew also hit a work stoppage along the way.';
  return {
    title:endings[path.stop], place:'The project record', line, scene:'ending',
    prompt:'Open a report from the file',
    figures:figures([['Agreement signed',month(path.agreement)],['Withdrawal',month(path.gridWithdrawal)]]),
    choices:[
      prop('headline',config.metrics[0][1],'ledger','The headline result','▥'),
      prop('all','All model figures','ledger','The full case file','▤'),
      prop('other','Supporting figures','ledger','Signing, exits, and timing','≋')
    ]
  };
}
