from pathlib import Path
import json
root=Path(__file__).resolve().parent
rows=[
("cantilever-beam-2d","Planar cantilever beam"),("sand-2d","Planar sand"),("sand-emitter-2d","Planar sand emitter"),
("elasticity","Elasticity"),("elastic-cut-2d","Planar elastic cut"),("dam-break","Dam break"),
("cohesion-sweep","Cohesion sweep"),("snowballs","Snowballs"),("hourglass","Hourglass"),
("cantilever-beam","Spatial cantilever beam"),("sand","Spatial sand"),("sand-emitter","Spatial sand emitter"),
("heightfield","Heightfield"),("elastic-cut","Spatial elastic cut"),("erosion","Erosion"),
("snow","Snow"),("jelly-drop","Jelly drop")]
platforms=['comparisons-metal-direct-corrected-path','comparisons-linux-matched','comparisons-chrome-direct-mac']
lines=['| Example | Tick 1 | Tick 180 | Metal | Vulkan | Chrome |','| --- | ---: | ---: | --- | --- | --- |']
for slug,title in rows:
    scores=[root/d/(slug+'.json') for d in platforms]
    if slug=='elasticity':
        scores[-1]=root/'chromium-protocol-controls'/'elasticity-ordinary.json'
    cards=[json.loads(file.read_text()) for file in scores]
    counts={g['gate']:g['bevy'] for g in cards[0]['gates'] if g['gate'] in ('tick1.particles','tick180.particles')}
    links=['['+{'pass':'Pass','fail':'Miss'}[d['status']]+'](2026-12-04-nexus-bevy-mpm-evidence/'+str(f.relative_to(root))+')' for f,d in zip(scores,cards)]
    lines.append('| '+' | '.join([title,f"{counts['tick1.particles']:,}",f"{counts['tick180.particles']:,}",*links])+' |')
(root/'scene-table.md').write_text('\n'.join(lines)+'\n')
