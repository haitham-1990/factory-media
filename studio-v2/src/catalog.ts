// Original parameterized production presets. IDs are stable; variants are not unique engines.
const make=(family:string,names:string[],extra={})=>names.map((id,i)=>({id,family,variant:i,...extra}));
export const scenes=[
 ...make('archive',['archive-hero','archive-evidence','archive-portrait','archive-compare','archive-collage']),
 ...make('document',['document-reveal','document-highlight','document-stack','document-detail']),
 ...make('timeline',['timeline-vertical','timeline-horizontal','timeline-milestones']),
 ...make('data',['data-stat','data-bar','data-line','data-donut']),
 ...make('map',['map-route','map-focus','map-comparison']),
 ...make('science',['science-orbit','science-scale','science-mechanism']),
 ...make('editorial',['editorial-question','editorial-quote','editorial-payoff'])
];
export const transitions=[
 ...make('wipe',['wipe-right','wipe-left','wipe-up','wipe-down']),
 ...make('iris',['iris-open','iris-close','iris-offset']),
 ...make('slide',['slide-right','slide-left','slide-up','slide-down']),
 ...make('paper',['paper-right','paper-left','paper-top','paper-bottom']),
 ...make('flash',['flash-white','flash-gold','flash-dark']),
 ...make('zoom',['zoom-in','zoom-out','zoom-focus']),
 ...make('split',['split-horizontal','split-vertical','split-diagonal']),
 ...make('fade',['fade-soft','fade-fast','fade-black']),
 ...make('shutter',['shutter-horizontal','shutter-vertical','shutter-diagonal'])
];
export const cameras=[
 ...make('push',['push-soft','push-medium','push-dramatic']),
 ...make('pull',['pull-soft','pull-medium','pull-dramatic']),
 ...make('pan',['pan-left','pan-right','pan-up','pan-down']),
 ...make('tilt',['tilt-left','tilt-right']),
 ...make('orbit',['orbit-left','orbit-right','orbit-rise'])
];
export const typography=[
 ...make('rise',['rise-soft','rise-fast','rise-deep']),
 ...make('reveal',['reveal-right','reveal-left','reveal-up','reveal-down']),
 ...make('scale',['scale-number','scale-keyword','scale-poster']),
 ...make('highlight',['highlight-gold','highlight-teal','highlight-white']),
 ...make('type',['type-words-slow','type-words-fast']),
 ...make('fade',['fade-in','fade-stagger','fade-punch']),
 ...make('underline',['underline-sweep','underline-draw'])
];
export const dataPresets=[
 ...make('bar',['bar-basic','bar-ranked','bar-highlight','bar-comparison','bar-stacked']),
 ...make('line',['line-trend','line-points','line-area','line-comparison']),
 ...make('donut',['donut-thin','donut-thick','donut-accent']),
 ...make('number',['number-count','number-percent','number-year','number-delta']),
 ...make('grid',['grid-10','grid-20','grid-50','grid-100'])
];
export const maps=[
 ...make('route',['route-great-circle','route-direct','route-dashed','route-multistop','route-glow']),
 ...make('focus',['focus-city','focus-region','focus-country','focus-dual','focus-radius']),
 ...make('compare',['compare-two','compare-three','compare-distance','compare-before','compare-after'])
];
export const textures=[
 ...make('paper',['paper-ivory','paper-warm','paper-gray','paper-dark','paper-newsprint']),
 ...make('grain',['grain-fine','grain-medium','grain-coarse','grain-dust','grain-film']),
 ...make('light',['light-gold','light-cool','light-spot','light-edge','light-sweep']),
 ...make('shade',['shade-soft','shade-deep','shade-side','shade-top','shade-bottom']),
 ...make('grid',['grid-dots','grid-lines','grid-cross','grid-coordinate','grid-scan'])
];
export const soundFamilies=['whoosh','impact','tick','riser','ambient'];
export const sounds=soundFamilies.flatMap(f=>Array.from({length:10},(_,i)=>({id:f+'-'+String(i+1).padStart(2,'0'),family:f,variant:i})));
export const catalog={scenes,transitions,cameras,typography,dataPresets,maps,textures,sounds};
export const lookup=(list:any[],id:string)=>{const p=list.find(x=>x.id===id);if(!p)throw Error('Unknown preset '+id);return p;};
