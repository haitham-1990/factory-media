import fs from 'fs';
import {geoMercator, geoPath, geoArea} from 'd3-geo';
const d=JSON.parse(fs.readFileSync('../geo_om.json'));
const fix=f=>{const g=f.geometry;const polys=g.type==='Polygon'?[g.coordinates]:g.coordinates;
 const out=polys.map(p=>p.map(r=>r.slice().reverse()));
 let ff={type:'Feature',properties:f.properties,geometry:{type:'MultiPolygon',coordinates:out}};
 if(geoArea(ff)>2*Math.PI) ff.geometry.coordinates=polys; return ff;};
const fc={type:'FeatureCollection',features:d.features.map(fix)};
const W=+process.argv[2],H=+process.argv[3];
const proj=geoMercator().fitExtent([[20,20],[W-20,H-20]],fc);
const path=geoPath(proj);
const ar={'Musandam':'مسندم','Al Batnah North':'شمال الباطنة','Al Buraymi':'البريمي','Al Dhahira':'الظاهرة','Dhofar':'ظفار','Al Wusta':'الوسطى','Ash Sharqiyah South':'جنوب الشرقية','Ash Sharqiyah North':'شمال الشرقية','Muscat':'مسقط','Al Batnah South':'جنوب الباطنة','Ad Dakhliyah':'الداخلية'};
const res=fc.features.map(f=>({en:f.properties.name,ar:ar[f.properties.name],d:path(f),c:path.centroid(f),b:path.bounds(f)}));
// city pins (lon,lat)
const cities={'صحار':[56.71,24.35],'نزوى':[57.53,22.93],'صلالة':[54.09,17.02],'صور':[59.53,22.57],'خصب':[56.25,26.18],'عبري':[56.52,23.23],'مطرح':[58.57,23.62],'الرستاق':[57.42,23.39],'إبراء':[58.53,22.69],'هيماء':[56.28,19.96],'البريمي':[55.79,24.25],'بهلا':[57.30,22.97],'مصيرة':[58.80,20.6],'الدقم':[57.7,19.66],'جعلان':[59.33,22.0],'شناص':[56.47,24.74],'ثمريت':[54.02,17.67],'بركاء':[57.88,23.68]};
const pins=Object.fromEntries(Object.entries(cities).map(([k,v])=>[k,proj(v)]));
fs.writeFileSync('../map.json',JSON.stringify({W,H,feats:res,pins}));
console.log(res.map(r=>r.ar+' '+r.c.map(Math.round)).join('\n'));
