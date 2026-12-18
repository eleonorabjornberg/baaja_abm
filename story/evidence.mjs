export const STORIES = {
  pjm: {
    tag: 'EXPERIMENT 7 · GRID AGENTS / PJM', title: 'The Grid Queue', caption: '“How much to connect?”',
    lede: 'A power project needs a grid connection. Decide which cost the developer sees before their commitment binds.',
    chapters: [['▣', 'File a request'], ['≋', 'Open the estimate'], ['◆', 'Make it binding'], ['⌁', 'Reach the grid'], ['▥', 'Compare outcomes']],
    metrics: [['online', 'Online by 2041', 'GW'], ['signed', 'Projects signing', 'GW'], ['first', 'First-result exits', 'GW'],
      ['late', 'Agreement-stage exits', 'GW'], ['gap', 'Estimate to agreement', 'months']],
    splash: ['Join the cluster!', 'The first envelope', 'Sign here?', 'Fate of the project', 'Show your work'],
    rules: [
      'Most grid operators in this model study projects in batches. A batch starts after the previous one, and more live requests can make it take longer.',
      'Each developer has a modeled limit for what it can spend on grid upgrades. The same estimate can be affordable for one developer and too expensive for another.',
      'After requests leave, the model can redraw upgrade costs for the projects still in the queue. The two evidence sets change which cost revisions the model draws from.',
      'New requests respond to waiting times and projected power shortages. Transmission can make room for more projects, so one project’s path can affect those behind it.',
      'The comparison changes the rule and reuses the model’s random draws. The PJM postings show real exits and reported costs. Their missing later costs stay missing.'
    ],
    guide: 'Signing date and cost disclosure are separate choices. Change one at a time and compare the same set of model outputs.',
  },
  permit: {
    tag: 'EXPERIMENT 1 · FEDERAL PERMITTING', title: 'Permit to Wait', caption: '“Which clock is running?”',
    lede: 'Follow a project with a federal review and see what the permitting provisions change before construction.',
    chapters: [['▣', 'File a request'], ['▤', 'Enter review'], ['◷', 'Check the clock'], ['✓', 'Read the outcome'], ['▥', 'Compare outcomes']],
    metrics: [['online', 'Online by 2041', 'GW'], ['permit', 'Median renewable permit time', 'months'], ['decisions', 'Renewable decisions', 'count'], ['reviews', 'EIS per year', 'count']],
    splash: ['File received!', 'Take a number', 'Tick. Tick.', 'Is the gate open?', 'Read the clocks'],
    rules: [
      'The model draws which projects need federal review using a different probability for each technology.',
      'Review type matters: a categorical exclusion, environmental assessment, and environmental impact statement each get their own time distribution.',
      'The bill’s time limits bind for only a share of projects in the model. That share is an assumption you can see whenever this scene shows time cut.',
      'The project waits for its last outstanding gate. A faster review can leave the grid as the step that still determines the build date.',
      'The permit clock stops at the decision, while the build clock runs all the way to operation. Compare both before drawing a conclusion.'
    ],
    guide: 'A shorter federal review may change the construction date. Check the individual file and the aggregate results separately.',
  },
  court: {
    tag: 'EXPERIMENT 2 · LITIGATION', title: 'Objection Pending', caption: '“Your honor, the turbines can wait.”',
    lede: 'Follow the case after a federal decision and compare whether a challenge, a pause, or a court outcome changes the build.',
    chapters: [['▣', 'File a request'], ['▤', 'Federal decision'], ['⚖', 'Read the docket'], ['⌁', 'Check construction'], ['▥', 'Compare outcomes']],
    options: { baseline: 'Current law', reform: 'BAAJA court provisions' },
    metrics: [['online', 'Online by 2041', 'GW'], ['suits', 'Lawsuits simulated', 'count'], ['court', 'Renewable challenger wins', 'count']],
    splash: ['Case opening', 'Decision posted', 'Order in the court!', 'Back to site?', 'Review the docket'],
    rules: [
      'A project’s technology and federal review type both affect the chance of a lawsuit in the model.',
      'The model draws lawsuits after a federal decision using rates estimated from past federal cases. State litigation is outside this experiment.',
      'If a lawsuit is filed, the model draws whether work pauses and whether the challenger wins. When the challenger wins, the model can also set the approval aside.',
      'A sponsor’s withdrawal clock continues while a lawsuit or pause delays the project. A sponsor may leave before the court decides.',
      'The case count covers all modeled technologies. A decrease in cases can have a small effect on capacity if few cases would have stopped construction.'
    ],
    guide: 'Compare the court provisions with current law. A lawsuit, a pause, and a decision blocking the project are different events.',
  },
  grid: {
    tag: 'EXPERIMENT 3 · INTERCONNECTION SPEED', title: 'The Slow Wire', caption: '“Permission to energize?”',
    lede: 'The crew needs a permit and a way to connect to the power grid. Choose a study schedule and see which one keeps the crew waiting.',
    chapters: [['▣', 'File a request'], ['⌁', 'Wait on the grid'], ['◷', 'Find the last gate'], ['⚡', 'Try to build'], ['▥', 'Compare outcomes']],
    options: { baseline: 'Current law', 'same-pace': 'BAAJA · same study pace', reform: 'BAAJA · 10% shorter studies' },
    metrics: [['online', 'New capacity online by 2041', 'GW'], ['renew', 'New renewables online by 2041', 'GW'], ['build', 'Median time to operation for renewables', 'months']],
    splash: ['Request in!', 'Queue music', 'Two clocks', 'Send the crew!', 'Check the stopwatch'],
    rules: [
      'The early experiments draw a study time for each region. The projects do not form a shared queue until Experiment 7.',
      'The bill scenario tests a 10% cut to study months after the rule takes effect in the six covered grid regions. The wider experiment tests 0–42%.',
      'A project needs both permits and a grid connection. Work waits for whichever of those finishes last.',
      'Sponsors have a modeled withdrawal clock. Faster studies can get some projects into construction before that clock runs out.',
      'Both BAAJA routes keep the bill’s other modeled provisions. Comparing those two routes isolates the assumed change in study time.'
    ],
    guide: 'Compare the two BAAJA routes to isolate the shorter study. Then check whether the permit still sets the build date.',
    scope: 'One paired simulated project and separate national results for new capacity. The same-pace and reform scenarios differ only in the assumed grid study reduction. The baseline is current law. Path dates are month numbers on the simulation clock. The project start is its request month. waitMonths measures elapsed time from request to operation, and waitClock is the modeled limit on pre-build waiting. Null means unavailable.',
  },
  certainty: {
    tag: 'EXPERIMENT 4 · PERMIT CERTAINTY', title: 'The Stop-Work Stamp', caption: '“I thought we had a permit.”',
    lede: 'You got the permit. Something can still go wrong before the ribbon-cutting. Follow a project across a change of administration.',
    chapters: [['▣', 'File a request'], ['▤', 'Get the permit'], ['⚑', 'Face a turnover'], ['⌁', 'Check the site'], ['▥', 'Compare outcomes']],
    options: { baseline: 'BAAJA without Sec. 1401', reform: 'BAAJA with Sec. 1401' },
    metrics: [['halted', 'Capacity hit by a halt', 'GW']],
    splash: ['On the books', 'Permit stamped', 'Tools down?', 'Back on site?', 'Count the halts'],
    rules: [
      'The paired routes use the same simulated political future so you can see what the modeled protection changes.',
      'The model checks for work stoppages after a project gets permitted and before it goes online.',
      'A hostile turnover can trigger a halt. The chance differs by technology, and the central Sec. 1401 scenario halves that risk.',
      'A halt adds time and can trigger cancellation. The model also allows work to resume.',
      'The experiment compares the same bill provisions with and without Sec. 1401. Aggregate halted capacity can change even if your project is unaffected.'
    ],
    guide: 'Check the single project and the national totals. The modeled protection can lower overall halted capacity even when a specific project is halted in both runs.',
    scope: 'One paired project draw under the same simulated political path and separate national averages under random politics. Both routes include the other modeled BAAJA provisions. Sec. 1401 halves the modeled chance of a halt in the central scenario and some projects still halt. The aggregate halted metric is GW of capacity that experienced a halt. It does not measure permanent losses. Path dates are month numbers on the simulation clock. Null means unavailable.',
  },
  control: {
    tag: 'EXPERIMENT 5 · DECISION CONTROL', title: 'Who Holds the Switch?', caption: '“Whose project gets through?”',
    lede: 'Follow a project through approvals, then look at who owns the new capacity and which power markets see the gains.',
    chapters: [['▣', 'File a request'], ['⇄', 'Find the market'], ['⌁', 'Clear the grid'], ['⚡', 'Check the build'], ['▥', 'Compare outcomes']],
    options: { baseline: 'Current law', reform: 'BAAJA · 15% shorter studies' },
    metrics: [['online', 'New capacity online by 2041', 'GW'], ['iso', 'New capacity in ISO/RTO markets', 'GW'], ['other', 'New capacity in non-ISO markets', 'GW'], ['utility', 'Estimated utility-owned', 'GW'], ['merchant', 'Estimated merchant or other', 'GW']],
    splash: ['Project on paper', 'Meet your market', 'The grid gate', 'Who gets through?', 'Follow the capacity'],
    rules: [
      'The model draws market and region using observed shares of grid requests for each technology.',
      'A market is the setting for the project, while utility and merchant ownership tell you who controls the capacity. One label cannot tell you the other.',
      'The faster-study assumption applies to covered RTOs and ISOs. Some markets shown in the ISO totals can still fall outside this rule.',
      'Sponsors still face the withdrawal clock. A shorter modeled connection time can help some sponsors reach the build.',
      'Market totals classify the capacity by where it comes online. The ownership figures in the experiment use a separate utility-versus-merchant grouping.'
    ],
    guide: 'Compare where capacity comes online with the separate estimate of who owns it. Ownership shares come from new capacity in EIA-860 and are applied by technology.',
    scope: 'One paired simulated project and separate national results. Market means ISO/RTO or non-ISO, and studyCutCovered says whether the 15% shorter study applies to the project’s region under reform. Reform also includes the other modeled BAAJA provisions. No individual owner is assigned. technologyUtilityShare is a historical proportion of U.S. new MW owned by utilities in this technology. ISO and non-ISO total the same new capacity as the separately estimated utility-owned and merchant/other split. Path dates are simulation month numbers. Null means unavailable.',
  },
  supply: {
    tag: 'EXPERIMENT 6 · SUPPLY AND ADEQUACY', title: 'The Lights Are On. Enough?', caption: '“What happens at peak?”',
    lede: 'Get a project built, then zoom out and see how the model counts its contribution when the regional grid needs power most.',
    chapters: [['▣', 'File a request'], ['⌁', 'Connect to the grid'], ['☼', 'Check the peak'], ['⚡', 'Add to the fleet'], ['▥', 'Compare outcomes']],
    options: { baseline: 'Current law', reform: 'BAAJA · 10% shorter studies' },
    metrics: [['firm', 'Firm capacity in 2041', 'GW'], ['installed', 'Installed capacity in 2041', 'GW'], ['shortfall', 'Total regional reserve shortfall in 2041', 'GW'], ['below', 'Average regions below target in 2041', 'count']],
    splash: ['One more project', 'Hook it up', 'Peak hour!', 'Zoom out', 'Count the reserve'],
    rules: [
      'The experiment starts with an existing regional fleet, then adds new projects and removes plants as they retire.',
      'Getting more projects through the queue can change future supply. This experiment keeps arrival rates fixed when a region falls short.',
      'The model applies a peak-capacity credit to wind, solar, and batteries. A project’s advertised MW and its contribution at peak can differ.',
      'Each region has a reserve target above forecast peak demand. The model compares that target with available capacity and firm transfers.',
      'National shortfall sums gaps in the regions below target. Surplus in one region does not automatically cover a gap in another.'
    ],
    guide: 'A region with a surplus can appear beside one below its planning target. The national shortfall adds the gaps in the regions that fall short.',
    scope: 'One selected paired project and separate 2041 regional and national averages. peakCreditMW is the project’s accredited contribution if online, including any regional adjustment for new capacity. Zero means this project contributes no operating supply at the cutoff. regionalReserveMargin and reserveTarget are fractions of peak demand, so 0.15 means 15%. National reserve shortfall sums shortages relative to each regional target. The number of regions below target is an average across runs. Reform includes the other modeled BAAJA provisions alongside the assumed study cut. Path dates are simulation month numbers. Null means unavailable.',
  }
};

export const DEFAULT_PJM = 'pjm:first-now';
export const PJM_CHOICES = {
  baseline: 'Current process', 'first-now': 'First estimate · sign at first result',
  'first-later': 'First estimate · current agreement date',
  'revised-now': 'Revised cost · sign at first result',
  'revised-later': 'Revised cost · current agreement date'
};
export const POLICY = { baseline: 'Current law', reform: 'Proposed provisions' };
export const SOURCES = { pjm: 'PJM pooled requests', spp: 'SPP survivors' };
export const OUTCOME = {
  online: 'Online by 2041', withdrawn_first: 'Left at the first decision',
  withdrawn_agreement: 'Left at the agreement stage', withdrawn: 'Sponsor withdrew',
  stopped: 'Project stopped', after_horizon: 'Still pending at the 2041 cutoff'
};

export function caseLabel(story, key) {
  if (story !== 'pjm') return (STORIES[story].options ?? POLICY)[key];
  const [source, design] = key.split(':');
  return PJM_CHOICES[design] + ' · ' + SOURCES[source];
}

export function metricsFor(story, record) {
  if (story === 'pjm') return {
    online: record.pjm_online.mean, signed: record.total.signed, first: record.total.left_first,
    late: record.total.left_agreement, gap: record.total.months_result_to_agreement
  };
  if (record.metrics) return record.metrics;
  const totals = record.totals;
  return { online: totals.GW_new.mean, permit: totals['median_months_to_permit | Renewable (new)']?.mean,
    decisions: totals['decisions | Renewable (new)']?.mean, reviews: totals.EIS_per_year_total.mean,
    suits: totals.suits_total.mean, court: Object.entries(totals).filter(([label]) => label.startsWith('challenger wins:') && label.endsWith(' | Renewable (new)'))
      .reduce((sum, [,result]) => sum + result.mean, 0) };
}

export function candidatesFor(story, key) {
  if (story === 'grid') return ['same-pace', 'reform', 'baseline'].filter(candidate => candidate !== key);
  if (story !== 'pjm') return [key === 'baseline' ? 'reform' : 'baseline'];
  const [source, design] = key.split(':');
  const other = source === 'pjm' ? 'spp' : 'pjm';
  if (design === 'baseline') return [source + ':first-now', source + ':revised-now', other + ':baseline'];
  const [cost, signing] = design.split('-');
  return [source + ':' + (cost === 'first' ? 'revised' : 'first') + '-' + signing,
    source + ':' + cost + '-' + (signing === 'now' ? 'later' : 'now'),
    other + ':' + design, source + ':baseline'];
}

export function lastGridGate({gridReady, permitClear}) {
  if (gridReady == null || permitClear == null) return null;
  if (gridReady === permitClear) return 'both';
  return gridReady > permitClear ? 'grid' : 'permit';
}

export function briefing(data, story, projectId, key, compare, metrics) {
  if (!Object.hasOwn(STORIES, story)) return null;
  const config = STORIES[story];
  const issue = data[story];
  if (!config || !issue || !Object.hasOwn(issue.cases, key) || !candidatesFor(story, key).includes(compare)) return null;
  const project = issue.projects.find(item => item.id === projectId);
  if (!project) return null;
  const current = metricsFor(story, issue.cases[key]);
  const alternative = metricsFor(story, issue.cases[compare]);
  return {
    story: config.title, project: { tech: project.tech, mw: project.mw, region: project.region, seed: project.seed,
      ...(['grid','control'].includes(story) && {start:project.start}),
      ...(story === 'control' && {market:project.market,studyCutCovered:project.studyCutCovered,technologyUtilityShare:project.technologyUtilityShare}),
      ...(story === 'supply' && {reserveTarget:project.reserveTarget}) },
    selected: { id: key, name: caseLabel(story, key), path: project.paths[key], outcome: OUTCOME[project.paths[key].stop] },
    comparison: { id: compare, name: caseLabel(story, compare), path: project.paths[compare], outcome: OUTCOME[project.paths[compare].stop] },
    metrics: config.metrics.filter(([id]) => metrics.includes(id)).map(([id, label, unit]) =>
      ({ label, unit, selected: current[id], comparison: alternative[id] })),
    assumptions: config.rules,
    alternatives: candidatesFor(story, key).map(id => ({ id, label: caseLabel(story, id) })),
    scope: config.scope ?? (story === 'court'
      ? 'One selected paired model draw and separate experiment-wide averages for federal cases only. The case-rate inputs are from 2001–22. Path dates such as online and gridReady are month numbers on the simulation clock. The waitClock and waitMonths fields are durations measured from the project request. Null means unavailable.'
      : 'One selected modeled project and separate experiment-level model outputs. The optional PJM observed panel is historical evidence. Null means unavailable.'),
    ...(story === 'pjm' && { datedContext: 'PJM TC1, May 2024 to May 2026. Phase I cohort 306 requests and 62.6 GW. The SPP revisions were measured on survivors. Policies and producer value are model assumptions.',
      onlineDelta: issue.cases[key].diff_pjm_online, pairedRuns: issue.meta.n_runs, nationalComparison: issue.national })
  };
}
