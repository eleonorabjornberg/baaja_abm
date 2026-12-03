const prop = (value, label, kind, detail) => ({value, label, kind, detail});

export function reelOrder() {
  return ['intro', 'project', 'policy', 'perspective', 'record', 'report'];
}

export function reelCase(choices) {
  return choices.policy ?? 'baseline';
}

export function reelShot(stage, {issue, config, choices, project, key, month, formatter}) {
  const path = project.paths[key];
  const waits = date => formatter(date - project.start,'months');

  if (stage === 'intro') return {
    title:config.title, place:'In the dispatch office', scene:'case-site',
    line:'The dispatcher puts a new request on the map. It tells her where the plant could connect. At the next desk, an analyst uses a different set of records to estimate who would own the new capacity.',
    prompt:'Pick up the dispatch file',
    choices:[prop('begin','Open the dispatch file','case-file')]
  };

  if (stage === 'project') return {
    title:'Three different markets', place:'The intake counter', scene:'folders',
    line:'Choose the project to follow. The files span areas with a regional grid operator and the non-ISO West.',
    prompt:'Pull one project folder',
    choices:issue.projects.map(item=>prop(item.id,item.tech,'folder',formatter(item.mw,'MW') + ' · ' + item.region))
  };

  if (stage === 'policy') return {
    title:'Two memos for the dispatcher', place:'The planning desk', scene:'case-policy',
    line:'One memo keeps current law. The other applies BAAJA and tests a 15% shorter study in covered grid regions.',
    prompt:'Open one memo',
    choices:[
      prop('baseline','Current law','case-left','Keep the existing process.'),
      prop('reform','BAAJA · 15% cut','case-right','Apply the bill and the modeled study cut.')
    ]
  };

  if (stage === 'perspective') return {
    title:'The map and the ledger', place:'The analyst’s table', scene:'case-props',
    line:'The map sorts new capacity by grid market. The ledger estimates how much of that capacity is utility-owned.',
    prompt:'Which record do you open first?',
    choices:[
      prop('market','Follow the market map','case-left','Find which rules reach this site.'),
      prop('owner','Open the ownership ledger','case-right','See how the model estimates ownership.')
    ]
  };

  if (stage === 'record') {
    const market = choices.perspective === 'market';
    const percent = formatter(project.technologyUtilityShare * 100,'count') + '%';
    const coverage = project.studyCutCovered
      ? 'This region is covered by the modeled study cut. '
      : 'This region sits outside the modeled study cut. ';
    return {
      title:market ? 'Find the project on the map' : 'The analyst checks the ledger',
      place:'The analyst’s table', scene:'case-props',
      line:market
        ? project.region + ' is in the ' + project.market + ' group. ' + coverage +
          (path.gridReady == null ? 'The grid date is unavailable.' : 'The grid is ready ' + waits(path.gridReady) + ' after the request on this route.')
        : 'Utilities owned ' + percent + ' of new U.S. ' + project.tech.toLowerCase() + ' capacity in the historical input. The model applies that share to this technology’s totals.',
      note:market ? undefined : 'The analyst estimates ownership across projects. This file has no assigned owner.',
      prompt:'Check the project’s final status',
      choices:[prop('read','Follow the project',market ? 'case-left' : 'case-right')]
    };
  }

  const endings = {
    online:['The project comes online','The project starts supplying power in ' + month(path.online).toLowerCase() + ' of the simulation.'],
    withdrawn:['The sponsor withdraws','The sponsor leaves before the project starts supplying power.'],
    stopped:['The project stops','The model records the project stopping before it supplies power.'],
    after_horizon:['Still waiting in 2041','The project is still in progress at the end of the simulation.']
  };
  const [title,line] = endings[path.stop];
  return {
    title, line, place:'The dispatch archive', scene:'folders',
    prompt:'Pick a report to compare both routes',
    choices:[
      {...prop('market','By market','ledger','See capacity in each market group.'),metrics:['iso','other']},
      prop('all','Full comparison','ledger','Read the market and ownership figures.'),
      {...prop('owner','By ownership','ledger','Compare estimated utility and merchant capacity.'),metrics:['utility','merchant']}
    ]
  };
}
