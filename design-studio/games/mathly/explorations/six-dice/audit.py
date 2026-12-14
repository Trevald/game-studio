"""Run with the native Engine directory as argument. Only compiles a temporary copy."""
import pathlib,sys,tempfile,subprocess
engine=pathlib.Path(sys.argv[1])
s=(engine/'Solver.swift').read_text().split('    static func analyze(_ board')[0]
s=s.replace('target: Rational, cancelled','cancelled').replace('-> SolveAnalysis {','-> [Rational:SolveAnalysis] {').replace('return SolveAnalysis(combos: 0, solutionCount: 0)','return [:]').replace('if isFull && v != target { continue }','').replace('let isFull = mask == full','')
s=s.split('        var combos: UInt16 = 0, count = 0')[0]+"""
        var out = [Rational:SolveAnalysis]()
        for (k,e) in dp[full] {
            let v = k.value
            guard v.num > 0, [1,2,4].contains(v.den), v.num <= 500*v.den else {continue}
            let old = out[v] ?? SolveAnalysis(combos:0,solutionCount:0)
            out[v] = SolveAnalysis(combos:e.combos | old.combos, solutionCount:min(1000000,old.solutionCount+e.count))
        }
        return out
    }
}
var counts = [String:Int](), hands = 0, qualifying = 0
for a in 1...6 {for b in a...6 {for c in b...6 {for d in c...6 {for e in d...6 {
    hands += 1
    var found = false
    for (v,r) in Solver.analyze(values:[a,b,c,d,e]) {
        if r.difficulty == .expert {
            counts["expert",default:0]+=1
            if v.den == 1 {
                found=true
                counts["integer",default:0]+=1
                for t in Technique.allCases where r.usesTechnique(t) {counts[t.rawValue,default:0]+=1}
            }
        }
    }
    if found { qualifying += 1 }
}}}}}
print(hands, qualifying, counts)
"""
with tempfile.TemporaryDirectory() as tmp:
 p=pathlib.Path(tmp);(p/'main.swift').write_text(s)
 subprocess.run(['swiftc','-O',str(engine/'Board.swift'),str(engine/'Rational.swift'),str(engine/'Expression.swift'),str(p/'main.swift'),'-o',str(p/'audit')],check=True)
 subprocess.run([str(p/'audit')],check=True)
