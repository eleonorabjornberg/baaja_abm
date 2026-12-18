const prop = (value, label, kind, detail) => ({value, label, kind, detail});

export function reelOrder() {
  return ['intro', 'project', 'protection', 'notice', 'report'];
}

export function reelCase(choices) {
  return choices.protection ?? 'baseline';
}

export function reelShot(stage, {issue, config, project, key, month, formatter}) {
  const path = project.paths[key];

  if (stage === 'intro') return {
    title:config.title, place:'At the construction dock', scene:'case-site',
    line:'The permit is in the folder. Before the project can start supplying power, a new administration takes office and can order work to stop.',
    prompt:'Pick up the permit file',
    choices:[prop('begin','Open the permit file','case-file')]
  };

  if (stage === 'project') return {
    title:'Three permits on file', place:'The site office', scene:'folders',
    line:'Pick a project. The model follows its permit and checks for a stop-work order before it goes online.',
    prompt:'Pull a project folder',
    choices:issue.projects.map(item=>prop(item.id,item.tech,'folder',formatter(item.mw,'MW') + ' · ' + item.region))
  };

  if (stage === 'protection') return {
    title:'A new administration', place:'The public works desk', scene:'case-props',
    line:'The permit is already on file. In the central model scenario, Sec. 1401 cuts the chance of a halt in half. The incoming administration is the same in both runs.',
    prompt:'Choose the rules on the desk',
    choices:[
      prop('baseline','BAAJA without Sec. 1401','case-left','Keep the other modeled provisions.'),
      prop('reform','BAAJA with Sec. 1401','case-right','Apply the modeled permit protection.')
    ]
  };

  if (stage === 'notice') return {
    title:path.halted ? 'A stop-work order arrives' : 'The permit stays in force',
    place:path.halted ? 'The public works desk' : 'Back at the site',
    scene:path.halted ? 'case-props' : 'case-site',
    line:path.halted
      ? 'The crew receives a halt in this run. A stop can add time to the schedule or bring the project to an end.'
      : 'The model records no executive halt for this project on this route.',
    prompt:'Check what happens to the project',
    choices:[prop('read',path.halted ? 'Read the order' : 'Check the permit file',path.halted ? 'case-left' : 'case-file')]
  };

  const endings = {
    online:['The project comes online',(path.halted ? 'Work resumes. ' : '') + 'The project begins supplying power in ' + month(path.online).toLowerCase() + ' of the simulation.'],
    withdrawn:['The sponsor withdraws','The sponsor pulls out before the project starts supplying power.'],
    stopped:['The project stops','The model records the project stopping before it supplies power.'],
    after_horizon:['Still waiting in 2041','The project is still in progress when the simulation ends.']
  };
  const [title,line] = endings[path.stop];
  return {
    title, line, place:'The permit archive', scene:'folders',
    prompt:'Open the report to compare both runs',
    choices:[prop('all','Read the case record','case-archive')]
  };
}
