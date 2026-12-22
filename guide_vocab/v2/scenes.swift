let steps: [String:Int] = [:]
func typed(_ n: String,_ a: Double,_ b: Double) -> Seg { Seg(img:n,a:a,b:b,c0:(711,290,1.75),c1:(711,290,1.75),rings:[R(491.5,338,350,44)]) }
let scenes: [String:[Seg]] = [
 "hook1":[Seg(img:"home",a:0,b:1,c0:full,c1:(720,405,1.04))],
 "hook2":[Seg(img:"home",a:0,b:1,c0:(720,405,1.04),c1:(720,405,1.08))],
 "click":[Seg(img:"home",a:0,b:1,c0:full,c1:(720,500,1.4),k0:(1000,720),k1:(705,572),click:true,rings:[R(485.5,532,440,79.5)])],
 "topics":[Seg(img:"hub",a:0,b:1,c0:full,c1:(720,470,1.35))],
 "reading":[Seg(img:"reading",a:0,b:1,c0:full,c1:(360,540,1.7),rings:[R(36,417,627.5,360)])],
 "aloud":[Seg(img:"translate",a:0,b:0.45,c0:full,c1:(720,430,1.1),rings:[R(759.5,163,627.5,628)]),
          Seg(img:"aloud",a:0.45,b:1,c0:(400,330,1.6),c1:(400,340,1.75),k0:(391,180),k1:(368,430),click:true,rings:[R(374.5,163,34,34)])],
 "ontap1":[Seg(img:"words",a:0,b:0.55,c0:full,c1:(720,300,1.3),k0:(900,450),k1:(697,181),click:true,rings:[R(615,164,165,32)]),
          Seg(img:"type0",a:0.55,b:1,c0:(711,300,1.4),c1:(711,290,1.75))],
 "ontap2":[typed("type0",0,0.14),typed("type3",0.14,0.28),typed("type6",0.28,0.42),typed("type9",0.42,0.56),typed("type40",0.56,0.72),
          Seg(img:"type99",a:0.72,b:1,c0:(711,290,1.75),c1:(711,290,1.6))],
 "practise":[Seg(img:"exercises",a:0,b:0.2,c0:full,c1:full,k0:(880,300),k1:(736,80),click:true,rings:[R(703,66,66,26)]),
          Seg(img:"checked",a:0.2,b:0.55,c0:full,c1:(1000,330,1.4)),
          Seg(img:"writing",a:0.55,b:1,c0:full,c1:(560,330,1.35),k0:(800,500),k1:(300,275),click:true)],
 "mark":[Seg(img:"reading",a:0,b:0.22,c0:(1100,270,1.6),c1:(1150,260,1.75),k0:(1000,420),k1:(1372,127),click:true,rings:[R(1329,113,85,26)]),
          Seg(img:"mark",a:0.22,b:0.48,c0:(1150,260,1.75),c1:(1150,260,1.75),rings:[R(1329,113,85,26)]),
          Seg(img:"ticks",a:0.48,b:1,c0:full,c1:(720,360,1.35),rings:[R(309,187,210,27)])],
 "outro":[Seg(img:"home",a:0,b:1,c0:(720,405,1.04),c1:full)],
]
