import AVFoundation
// original track: 4-chord pop loop, synthesised. returns stereo samples @48k
func makeMusic(_ T: Double,_ S0: Double,_ E0: Double) -> [[Float]] {
  let sr = 48000.0, N = Int(T*sr)+48000; var L = [Double](repeating:0,count:N), Rr = L, send = L, duck = [Double](repeating:1,count:N)
  let bars = Int(((E0-S0)/1.92).rounded()), bar = (E0-S0)/Double(bars), b8 = bar/8, b16 = bar/16
  func hz(_ m: Int) -> Double { 440*pow(2,Double(m-69)/12) }
  var seed: UInt64 = 7; func rnd() -> Double { seed = seed &* 6364136223846793005 &+ 1442695040888963407; return Double(seed>>33)/Double(1<<30)-1 }
  func put(_ t: Double,_ d: Double,_ pan: Double,_ snd: Double,_ f: (Double) -> Double) { let s = Int(t*sr); for i in 0..<Int(d*sr) { let n = s+i; if n < 0 || n >= N { continue }
    let x = f(Double(i)/sr); L[n] += x*(1-pan); Rr[n] += x*(1+pan); send[n] += x*snd } }
  func pluck(_ t: Double,_ m: Int,_ v: Double,_ pan: Double,_ d: Double = 0.7) { let w = 2 * .pi*hz(m); put(t,d,pan,0.35) { x in
    let e = exp(-x*7)*min(1,x*500); return v*e*(sin(w*x)+0.5*sin(2*w*x)*exp(-x*9)+0.28*sin(3*w*x)*exp(-x*16)+0.16*sin(5*w*x)*exp(-x*28)) } }
  func pad(_ t: Double,_ d: Double,_ ms: [Int],_ v: Double) { for (j,m) in ms.enumerated() { for det in [-0.0025,0.0025] { let w = 2 * .pi*hz(m)*(1+det); put(t,d+0.25,(det > 0 ? 0.6:-0.6)*(j%2==0 ? 1 : -1),0.3) { x in
    let e = min(1,x/0.12)*min(1,max(0,(d+0.25-x)/0.25)); return v*e*(sin(w*x)+0.45*sin(2*w*x)+0.25*sin(3*w*x)+0.12*sin(4*w*x)) } } } }
  func bass(_ t: Double,_ m: Int,_ d: Double,_ v: Double) { let w = 2 * .pi*hz(m); put(t,d,0,0) { x in v*min(1,x*300)*min(1,(d-x)*60)*exp(-x*2.5)*tanh(1.6*(sin(w*x)+0.4*sin(2*w*x)+0.15*sin(3*w*x))) } }
  func kick(_ t: Double,_ v: Double) { put(t,0.32,0,0) { x in v*exp(-x*11)*sin(2 * .pi*(48*x+(1-exp(-x*38))*3.6)) }
    let s = Int(t*sr); for i in 0..<Int(0.26*sr) where s+i < N && s+i >= 0 { duck[s+i] = min(duck[s+i],0.45+0.55*Double(i)/(0.26*sr)) } }
  func clap(_ t: Double,_ v: Double) { var p = 0.0, q = 0.0; put(t,0.22,0.05,0.5) { x in let r = rnd(); p += 0.35*(r-p); q += 0.06*(p-q); let e = (x < 0.024 ? (fmod(x,0.008) < 0.005 ? 1 : 0.35) : 1)*exp(-x*22); return v*e*(p-q)*2 } }
  func hat(_ t: Double,_ v: Double,_ dc: Double) { var p = 0.0; put(t,0.16,0.25,0.05) { x in let r = rnd(); p += 0.6*(r-p); return v*(r-p)*exp(-x*dc) } }
  func crash(_ t: Double,_ v: Double) { var p = 0.0; put(t,1.8,0,0.4) { x in let r = rnd(); p += 0.5*(r-p); return v*(r-p)*exp(-x*2.6) } }
  // D – A – Bm – G
  let ch: [[Int]] = [[62,66,69],[61,64,69],[62,66,71],[62,67,71]], ro = [38,33,35,31]
  let mel: [[Int]] = [[81,0,78,0,81,83,0,78],[76,0,73,0,76,78,0,81],[78,0,74,0,78,81,0,83],[79,0,78,0,74,0,76,0]]
  // opening logo: rising notes + swell into the first beat
  for (i,m) in [62,66,69,74,78,81].enumerated() { pluck(0.12+Double(i)*(S0-0.3)/6,m,0.16+Double(i)*0.02,i%2==0 ? -0.4:0.4,1) }
  pad(0.05,S0-0.05,[50,57,62,66],0.05)
  do { var p = 0.0; put(S0-0.9,0.9,0,0.2) { x in let r = rnd(); p += (0.05+0.6*x)*(r-p); return 0.12*pow(x/0.9,2)*p } }
  crash(S0,0.2)
  for b in 0..<bars { let t = S0+Double(b)*bar, c = ch[b%4], r = ro[b%4], light = b < 2, fill = b == bars-1 || b%8 == 7
    pad(t,bar,c.map{$0-0},0.034)
    for i in 0..<16 where [0,3,6,8,10,12,14].contains(i) { pluck(t+Double(i)*b16,(c+[c[0]+12])[[0,2,1,3,2,1,3][[0,3,6,8,10,12,14].firstIndex(of:i)!]]+12,0.085,i%4==0 ? -0.35:0.35,0.5) }
    for i in 0..<8 { bass(t+Double(i)*b8,r+(i == 3 || i == 6 ? 12:0),b8*0.9,light ? 0.14:0.2) }
    for q in 0..<4 { kick(t+Double(q)*bar/4,light ? 0.4:0.55); if q%2==1 { clap(t+Double(q)*bar/4,light ? 0.16:0.3) } }
    for i in 0..<8 { hat(t+Double(i)*b8,i%2==1 ? 0.13:0.05,i%2==1 ? 28:60) }; if !light { for i in 0..<8 { hat(t+(Double(i)+0.5)*b8,0.035,80) } }
    if b >= 4 { for i in 0..<8 where mel[b%4][i] > 0 { pluck(t+Double(i)*b8,mel[b%4][i],0.12,0.1,0.9) } }
    if fill { for i in 12..<16 { clap(t+Double(i)*b16,0.12+0.05*Double(i-12)) } } ; if b%8 == 0 && b > 0 { crash(t,0.13) } }
  // closing logo: final chord
  kick(E0,0.6); crash(E0,0.24); bass(E0,38,1.5,0.22); pad(E0,1.3,[50,57,62,66,69],0.06); for (i,m) in [62,66,69,74,78,81,86].enumerated() { pluck(E0+Double(i)*0.05,m,0.16,Double(i%3-1)*0.5,1.5) }
  // pump, small reverb, soft clip
  var out: [[Float]] = [L,Rr].map { _ in [Float](repeating:0,count:N) }
  for (c,ds) in [(0,[1687,2243,2689,3119]),(1,[1777,2111,2797,3251])] { var w = [Double](repeating:0,count:N)
    for d in ds { var y = [Double](repeating:0,count:N), lp = 0.0; for n in d..<N { lp += 0.45*(y[n-d]-lp); y[n] = send[n-d]+0.74*lp }; for n in 0..<N { w[n] += y[n]*0.16 } }
    let s = c == 0 ? L : Rr; for n in 0..<N { out[c][n] = Float(tanh(0.95*(s[n]*(0.55+0.45*duck[n])+w[n]))) } }
  print("bars",bars,"bpm",240/bar); return out }
