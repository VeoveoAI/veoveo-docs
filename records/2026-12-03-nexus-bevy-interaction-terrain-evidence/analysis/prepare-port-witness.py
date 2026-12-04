"""Keep just two original spheres in each final Bevy app and identify them for exact observation."""
from pathlib import Path
s=Path(__file__).resolve().parent;code=s/'port-witness/crates'
f=code/'bevy_nexus3d/examples/trimesh.rs';t=f.read_text().replace('body_capacity: 14_201','body_capacity: 3').replace('let shape = j % 6;', 'if !matches!((j,i,k), (4,-9,-7)|(4,9,5)) {continue;}\n                let shape = j % 6;')
i=t.index('                let name = match (j, i, k) {');j=t.index('                inspect.name(entity, name);',i);t=t[:i]+'                let name=if i<0 {"terrain-probe-left"}else{"terrain-probe-right"};\n'+t[j:];f.write_text(t)
f=code/'bevy_nexus2d/examples/polyline.rs';t=f.read_text().replace('body_capacity: 30_001','body_capacity: 3').replace('let mut selected = [Entity::PLACEHOLDER; 4];','let mut selected = [Entity::PLACEHOLDER; 2];').replace('let kind = j % 4;', 'if !matches!((i,j),(17,3)|(81,3)){continue;}\n            let kind = j % 4;')
i=t.index('            match (i, j) {');j=t.index('            }\n',i)+len('            }\n');t=t[:i]+'            selected[usize::from(i==81)] = entity;\n'+t[j:];i=t.index('    for (entity, name) in selected.into_iter().zip([');j=t.index(']) {',i)+4;t=t[:i]+'    for (entity, name) in selected.into_iter().zip(["terrain-probe-left","terrain-probe-right"]) {'+t[j:];f.write_text(t)
