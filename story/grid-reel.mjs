import { lastGridGate } from './evidence.mjs';

const prop = (value, label, kind, detail) => ({value, label, kind, detail});
const regions = {'ISO-NE':'New England', MISO:'Midwest', NYISO:'New York'};

export function reelOrder() {
  return ['intro', 'project', 'dispatch', 'gates', 'tracking', 'report'];
}

export function reelCase(choices) {
  return choices.dispatch ?? 'baseline';
}

export function reelShot(stage, {issue, config, choices, project, key, month, formatter}) {
  const path = project.paths[key];

  if (stage === 'intro') return {
    title:config.title, place:'At the substation', scene:'yard',
    line:'The crew has a work order for a new power project. Before they can build, they need a permit and a grid study to find out what it takes to connect.',
    prompt:'Pick up the work order',
    choices:[prop('begin','Open the work order','grid-order')]
  };

  if (stage === 'project') return {
    title:'Three requests come in', place:'The dispatch office', scene:'folders',
    line:'Three projects are waiting for a connection in different regions. Pick the one the crew will follow.',
    prompt:'Pull a project file',
    choices:issue.projects.map(item=>prop(item.id,item.tech,'folder',formatter(item.mw,'MW') + ' · ' + (regions[item.region] ?? item.region)))
  };

  if (stage === 'dispatch') return {
    title:'Set the study clock', place:'The control desk', scene:'levers',
    line:'The bill sets no percentage for shortening the study. The model lets you try a 10% cut with the rest of the bill held in place.',
    prompt:'Throw one switch',
    choices:[
      prop('baseline','Current law','grid-lever','Keep the current rules.'),
      prop('same-pace','BAAJA · same pace','grid-lever','Apply the bill and keep the study time.'),
      prop('reform','BAAJA · 10% cut','grid-lever','Apply the bill and shorten covered study time.')
    ]
  };

  if (stage === 'gates') return {
    title:'Two files, one crew', place:'At the worksite', scene:'connections',
    line:'The permit office and the grid operator are working at the same time. The crew needs both clearances before it can start construction.',
    prompt:'Which file do you check first?',
    choices:[
      prop('permit','Check the permit','grid-permit','Open the yellow binder.'),
      prop('grid','Check the connection','grid-connector','Follow the cable to the grid.')
    ]
  };

  const lastGate = lastGridGate(path);
  if (stage === 'tracking') {
    const permit = choices.gates === 'permit';
    const checked = permit ? path.permitClear : path.gridReady;
    const timing = checked == null ? 'There’s no clearance date in that file.' :
      (permit ? 'The permit is clear ' : 'The grid connection is ready ') + formatter(checked - project.start,'months') + ' after the request.';
    const note = {
      both:'Both clearances arrive together in this run.',
      grid:'The grid connection is the last clearance the crew needs.',
      permit:'The permit is the last clearance the crew needs.'
    }[lastGate];
    return {
      title:permit ? 'The permit comes back' : 'The line gets a date',
      place:permit ? 'At the inspection trailer' : 'At the grid connection',
      scene:permit ? 'permit-detail' : 'grid-detail',
      line:timing, note,
      prompt:'Find out whether the crew can start',
      choices:[prop('read','Follow the project',permit ? 'grid-permit' : 'grid-connector')]
    };
  }

  const plannedWait = path.buildStart == null ? null : path.buildStart - project.start;
  const endings = {
    online:['The project comes online','The project starts supplying power in ' + month(path.online).toLowerCase() + ' of the simulation.'],
    withdrawn:['The sponsor pulls out',plannedWait != null && path.waitClock != null && plannedWait > path.waitClock
      ? 'The last clearance comes after the sponsor’s ' + formatter(path.waitClock,'months') + ' of waiting time. The sponsor withdraws.'
      : 'The model records the sponsor withdrawing before the project could supply power.'],
    stopped:['Work stops','The project stops before it can supply power in this run.'],
    after_horizon:['Still waiting in 2041','The project is still in progress when the simulation ends.']
  };
  const [title,line] = endings[path.stop];
  return {
    title, line, place:'The dispatch archive', scene:'folders',
    prompt:'Pick what goes in the report',
    choices:[
      prop('headline','New capacity','ledger','How much capacity reaches operation?'),
      prop('all','Full project file','ledger','Capacity, timing and the final outcome.'),
      prop('other','Renewable figures','ledger','New renewable capacity and time to operation.')
    ]
  };
}
