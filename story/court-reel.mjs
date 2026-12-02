const prop = (value, label, kind, detail) => ({ value, label, kind, detail });

export function reelOrder() {
  return ['intro', 'project', 'rules', 'docket', 'site', 'report'];
}

export function reelCase(choices) {
  return choices.rules === 'reform' ? 'reform' : 'baseline';
}

export function reelShot(stage, {issue, config, project, key, month, formatter}) {
  const path = project.paths[key];

  if (stage === 'intro') return {
    title:config.title, place:'Outside the courthouse', scene:'exterior',
    line:'Your power project has a federal approval. Someone can ask a court to review it. The crew is still waiting for a grid connection.',
    prompt:'Pick up the red case file',
    choices:[prop('begin','Open the case file','court-file')]
  };

  if (stage === 'project') return {
    title:'Three approvals on the clerk’s desk', place:'The filing room', scene:'folders',
    line:'Each file follows one simulated power project. Who gets sued and how the case goes are draws from the model.',
    prompt:'Pull one project file',
    choices:issue.projects.map(item=>prop(item.id,item.tech,'folder',formatter(item.mw,'MW') + ' · ' + item.region))
  };

  if (stage === 'rules') return {
    title:'Two sets of rules', place:'The filing window', scene:'rulebooks',
    line:'Which rules should apply to this approval? In the bill scenario, challengers face a 150-day filing window and limits on what the court can order.',
    prompt:'Open the book or the stamped packet',
    choices:[
      prop('baseline','Current law','court-book','Use the model’s current-law rules.'),
      prop('reform','BAAJA court provisions','court-packet','Apply the bill’s modeled filing and remedy rules.')
    ]
  };

  if (stage === 'docket') {
    const detail = path.vacated
      ? 'The judge sets aside the federal approval. The agency must revisit its decision.'
      : path.lost
        ? 'The challenger wins, and the federal approval stays in place.'
        : 'The challenger does not win. The federal approval stays in place.';
    return {
      title:path.sued ? 'The challenge reaches court' : 'The docket stays empty',
      place:path.sued ? 'Inside the courtroom' : 'Outside the courthouse',
      scene:path.sued ? 'hearing' : 'exterior',
      line:path.sued
        ? (path.paused ? 'The court orders a pause. ' : 'The case goes ahead without a court-ordered pause. ') + detail
        : 'No one files a federal lawsuit on this run. The approval can go straight back to the project team.',
      prompt:'Follow the file back to the site',
      choices:[path.sued ? prop('read','Read the court record','court-order') : prop('read','Take the approval back','court-file')]
    };
  }

  if (stage === 'site') {
    const gridWait = path.gridReady == null ? null : path.gridReady - project.start;
    const courtDelay = (path.paused || path.vacated) && path.permitClear != null
      ? path.permitClear - path.permitDecision : 0;
    return {
      title:'The crew checks the grid date', place:'At the project site', scene:'site',
      line:gridWait == null ? 'The file has no grid date for this run.' :
        'The connection is scheduled ' + formatter(gridWait,'months') + ' after the request. The sponsor’s modeled limit for waiting is ' + formatter(path.waitClock,'months') + '.',
      note:courtDelay > 0
        ? 'The court adds ' + formatter(courtDelay,'months') + ' before the federal approval clears. The model also counts that delay against the sponsor’s limit.'
        : undefined,
      prompt:'Check whether the crew gets to build',
      choices:[prop('read','Check the site plans','site-plan')]
    };
  }

  const endings = {
    online:['The project comes online','The project starts supplying power in ' + month(path.online).toLowerCase() + ' of the simulation.'],
    withdrawn:['The sponsor pulls out','The sponsor’s wait runs past its limit. The project never starts supplying power in this run.'],
    stopped:['The project stops','The model records the project stopping before it could supply power.'],
    after_horizon:['The project is still waiting','The run ends in 2041 with the project still in progress.']
  };
  const [title,line] = endings[path.stop];
  return {
    title, line, place:'The case archive', scene:'folders',
    prompt:'Pick a folder to compare both routes',
    choices:[
      prop('headline',config.metrics[0][1],'ledger','How much capacity reaches operation?'),
      prop('all','Full case file','ledger','Capacity and the court figures together.'),
      prop('other','Court figures','ledger','How many suits and challenger wins?')
    ]
  };
}
