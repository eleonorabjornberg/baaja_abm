const prop = (value, label, kind, detail) => ({value, label, kind, detail});

export function reelOrder() {
  return ['intro', 'project', 'policy', 'perspective', 'record', 'report'];
}

export function reelCase(choices) {
  return choices.policy ?? 'baseline';
}

export function reelShot(stage, {issue, config, choices, project, key, month, formatter}) {
  const path = project.paths[key];
  const online = path.stop === 'online';

  if (stage === 'intro') return {
    title:config.title, place:'Above the city', scene:'case-site',
    line:'The afternoon load is climbing. As old plants retire, the dispatcher has to know which new projects are ready and how much power the grid can count on at peak.',
    prompt:'Pick up the dispatch sheet',
    choices:[prop('begin','Open the dispatch sheet','case-file')]
  };

  if (stage === 'project') return {
    title:'Three projects on the board', place:'The dispatch office', scene:'folders',
    line:'Choose one project to follow from the queue to the busiest hour. Its rated capacity is printed on the file.',
    prompt:'Pull a project folder',
    choices:issue.projects.map(item=>prop(item.id,item.tech,'folder',formatter(item.mw,'MW') + ' · ' + item.region))
  };

  if (stage === 'policy') return {
    title:'The connection schedule', place:'The dispatch office', scene:'case-policy',
    line:'The first schedule follows current law. The second applies BAAJA and tests a 10% shorter study in covered grid regions.',
    prompt:'Open one schedule',
    choices:[
      prop('baseline','Current law','case-left','Use the existing connection rules.'),
      prop('reform','BAAJA · 10% cut','case-right','Use the bill and the modeled study cut.')
    ]
  };

  if (stage === 'perspective') return {
    title:'Two ways to count power', place:'The control room', scene:'case-props',
    line:'The plate lists what the equipment is rated for. The meter asks what the model counts on at peak demand.',
    prompt:'Which instrument do you check first?',
    choices:[
      prop('plate','Read the nameplate','case-left','See the project’s rated capacity.'),
      prop('peak','Read the peak meter','case-right','See what counts toward peak supply.')
    ]
  };

  if (stage === 'record') {
    const peak = choices.perspective === 'peak';
    return {
      title:peak ? 'What counts at peak' : 'The rating on the plate',
      place:'The control room', scene:'case-props',
      line:peak
        ? (online ? 'The model credits ' + formatter(path.peakCreditMW,'MW') + ' from this project toward peak supply in 2041.' :
          'This project is still outside the operating fleet at the 2041 cutoff. The model credits it with 0 MW at peak.')
        : 'The plate says ' + formatter(project.mw,'MW') + '. The same equipment rating goes into both runs.',
      note:peak ? 'Each region has its own reserve target above peak demand.' : undefined,
      prompt:'See whether the project joins the fleet',
      choices:[prop('read','Follow the project',peak ? 'case-right' : 'case-left')]
    };
  }

  const endings = {
    online:['The project joins the fleet','It starts supplying power in ' + month(path.online).toLowerCase() + ' of the simulation.'],
    withdrawn:['The sponsor withdraws','This project leaves the queue and never joins the operating fleet in this run.'],
    stopped:['The project stops','The model records the project stopping before it supplies power.'],
    after_horizon:['Still waiting in 2041','The project remains in progress at the cutoff.']
  };
  const [title,line] = endings[path.stop];
  return {
    title, line, place:'The system archive', scene:'folders',
    prompt:'Open the report to see the grid around your project',
    choices:[prop('all','Read the supply report','case-archive')]
  };
}
