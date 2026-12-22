let steps: [String:Int] = [:]
func typed(_ n: String,_ a: Double,_ b: Double) -> Seg { Seg(img:n,a:a,b:b,c0:(711,290,1.6),c1:(711,290,1.6)) }
let scenes: [String:[Seg]] = [
 "intro":[Seg(img:"home",a:0,b:1,c0:full,c1:(720,405,1.04))],
 "click":[Seg(img:"home",a:0,b:1,c0:full,c1:(720,500,1.4),k0:(1000,720),k1:(705,572),click:true,rings:[R(485.5,532,440,79.5)])],
 "topics":[Seg(img:"hub",a:0,b:1,c0:full,c1:(720,470,1.3))],
 "tabs":[Seg(img:"reading",a:0,b:1,c0:full,c1:(360,240,1.75),rings:[R(16,105,447,42)])],
 "aloud":[Seg(img:"reading",a:0,b:0.5,c0:(400,330,1.6),c1:(400,330,1.7),k0:(620,480),k1:(391,180),click:true,rings:[R(374.5,163,34,34)]),
          Seg(img:"aloud",a:0.5,b:1,c0:(400,330,1.7),c1:(400,340,1.75),k0:(391,180),k1:(368,430),click:true,rings:[R(374.5,163,34,34)])],
 "translate":[Seg(img:"trbtn",a:0,b:0.35,c0:full,c1:full,k0:(420,480),k1:(110,640),click:true,rings:[R(36,622,149,32)]),
          Seg(img:"translate",a:0.35,b:1,c0:full,c1:(720,430,1.05),rings:[R(759.5,163,627.5,628)])],
 "words":[Seg(img:"words",a:0,b:1,c0:full,c1:(520,320,1.5),k0:(600,520),k1:(204,228),click:true,rings:[R(178,215,51,25)])],
 "ontap":[Seg(img:"words",a:0,b:0.2,c0:full,c1:(720,300,1.25),k0:(900,450),k1:(697,181),click:true,rings:[R(615,164,165,32)]),
          typed("type0",0.2,0.42),typed("type3",0.42,0.54),typed("type6",0.54,0.64),typed("type9",0.64,0.74),typed("type40",0.74,0.84),typed("type99",0.84,1)],
 "exercises":[Seg(img:"exercises",a:0,b:0.45,c0:full,c1:full,k0:(880,300),k1:(736,80),click:true,rings:[R(703,66,66,26)]),
          Seg(img:"checked",a:0.45,b:1,c0:full,c1:(1000,330,1.35))],
 "writing":[Seg(img:"writing",a:0,b:1,c0:full,c1:(560,330,1.35),k0:(800,500),k1:(300,275),click:true)],
 "mark":[Seg(img:"reading",a:0,b:0.3,c0:(1100,270,1.6),c1:(1150,260,1.7),k0:(1000,420),k1:(1372,127),click:true,rings:[R(1329,113,85,26)]),
          Seg(img:"mark",a:0.3,b:0.55,c0:(1150,260,1.7),c1:(1150,260,1.7),rings:[R(1329,113,85,26)]),
          Seg(img:"ticks",a:0.55,b:1,c0:full,c1:(720,360,1.3),rings:[R(309,187,210,27)])],
 "outro":[Seg(img:"home",a:0,b:1,c0:(720,405,1.04),c1:full)],
]
