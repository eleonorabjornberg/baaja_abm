const choice = (value, label, kind, detail, mark) => ({value, label, kind, detail, mark});
const reviewNames = {
  CE: 'Categorical exclusion',
  EA: 'Environmental assessment',
  EIS: 'Environmental impact statement'
};

export function reelOrder() {
  return ['intro', 'project', 'review', 'gates', 'tracking', 'report'];
}

export function reelCase(choices) {
  return choices.review === 'reform' ? 'reform' : 'baseline';
}

export function reelShot(stage, {issue, config, choices, project, key, month, formatter}) {
  const path = project.paths[key];

  if (stage === 'intro') return {
    title:config.title, place:'At the survey site', scene:'field',
    line:'The survey crew has marked the site. Before construction, the developer needs to finish a federal environmental review and secure a grid connection.',
    note:'Changing the review schedule can change when the project is ready to build. There’s still a second gate to clear.',
    prompt:'Pick up the field notes',
    choices:[choice('begin','Open the field notes','folder','Follow a project through federal review','▤')]
  };

  if (stage === 'project') return {
    title:'Three projects in the filing tray', place:'The intake desk', scene:'field',
    line:'These three projects all go through federal review in this simulation. Pick a file to see what holds it up.',
    prompt:'Pull a project folder',
    choices:issue.projects.map(item=>choice(item.id,item.tech,'folder',formatter(item.mw,'MW') + ' · ' + item.region))
  };

  if (stage === 'review') {
    const review = reviewNames[path.review] ?? path.review;
    return {
      title:'The reviewer checks the calendar', place:'The federal review desk', scene:'field',
      line: review
        ? 'This file is marked ' + review.toLowerCase() + '. It tells the reviewer which kind of environmental work the project needs.'
        : 'The file is on the review desk. The reviewer pulls the schedule.',
      prompt:'Choose which rules the reviewer follows',
      choices:[
        choice('baseline','Use current rules','rulebook','Follow the schedule under current law.'),
        choice('reform','Apply the bill’s rules','deadline','Use the BAAJA permitting package, including its review deadlines.')
      ]
    };
  }

  if (stage === 'gates') return {
    title:'Two gates to the build', place:'At the worksite', scene:'field',
    line:'The environmental review and the grid connection are moving in parallel. The crew has to wait for both.',
    prompt:'Pick a gate to check first',
    choices:[
      choice('permit','Check the federal review','review-gate','Visit the reviewer holding the project file.'),
      choice('grid','Check the grid connection','grid-gate','Follow the line to the substation.')
    ]
  };

  if (stage === 'tracking') {
    const grid = choices.gates === 'grid';
    const file = choice('read','Follow the project','folder','See how the two schedules came together','▤');

    if (grid) return {
      title:'The line gets a date', place:'At the substation', scene:'grid',
      line:path.gridReady == null
        ? 'There’s no grid date in this project file.'
        : 'The grid connection is ready in ' + month(path.gridReady).toLowerCase() + '. Changing the federal review rules leaves this project’s grid date in place.',
      prompt:'See what happened at the site',
      choices:[file]
    };

    const duration = path.reviewStart == null || path.permitDecision == null ? null : path.permitDecision - path.reviewStart;
    return {
      title:'The review comes back', place:'At the federal review desk', scene:'review',
      line:duration == null
        ? 'The file has no recorded review decision.'
        : 'The review decision came ' + formatter(duration,'months') + ' after the federal review began.',
      note:key === 'reform' && path.reviewCut > 0
        ? 'A deadline cut ' + formatter(path.reviewCut,'months') + ' from one step in this run.'
        : undefined,
      prompt:'See what happened at the site',
      choices:[file]
    };
  }

  const online = path.stop === 'online';
  const timings = [['Federal review clears',path.permitClear],['Grid ready',path.gridReady],['Online',path.online]];
  return {
    title:online ? 'The project comes online' : path.stop === 'withdrawn' ? 'The sponsor withdraws' : 'The project stops',
    place:'The project record', scene:'ending',
    line:online
      ? 'The crew could start once both gates had cleared. The project started supplying power in ' + month(path.online).toLowerCase() + ' of this run.'
      : 'The project didn’t come online in this run. The dates in the file show when its gates would have cleared.',
    prompt:'Open a report to compare the two sets of rules',
    figures:timings.filter(([,value])=>value != null).map(([label,value])=>[label,month(value)]),
    choices:[
      choice('headline',config.metrics[0][1],'ledger','The total capacity reaching operation'),
      choice('all','All model figures','ledger','The full permitting comparison'),
      choice('other','Review figures','ledger','Review time, decisions and studies')
    ]
  };
}
