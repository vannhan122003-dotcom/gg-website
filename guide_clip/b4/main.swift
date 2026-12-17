import AppKit
import AVFoundation
// compose out.mp4 [t1,t2,... -> only write still frames]
struct V: Decodable { let k: String; let t: String; let d: Double }
let voice = try! JSONDecoder().decode([V].self, from: Data(contentsOf: URL(fileURLWithPath: ProcessInfo.processInfo.environment["VO"]! + ".json")))
struct SW: Decodable { let t: String; let s: Double }
struct SC: Decodable { let s: Double; let w: [SW] }
let subs = try! JSONDecoder().decode([String:[SC]].self, from: Data(contentsOf: URL(fileURLWithPath: "subs.json")))
let FW = 1920, FH = 1080, FPS = 30
typealias P = (Double, Double)
struct Seg { var img: String; var a: Double; var b: Double; var c0: (Double,Double,Double); var c1: (Double,Double,Double)
  var k0: P? = nil; var k1: P? = nil; var click = false; var rings: [CGRect] = [] }
func R(_ x: Double,_ y: Double,_ w: Double,_ h: Double) -> CGRect { CGRect(x:x,y:y,width:w,height:h) }
let full = (720.0,405.0,1.0)
let steps: [String:Int] = ["click":1,"login":2,"levels":3,"list":4,"start":4,"run":4,"score":5]
let scenes: [String:[Seg]] = [
 "intro":[Seg(img:"home",a:0,b:1,c0:full,c1:(720,405,1.04))],
 "click":[Seg(img:"home",a:0,b:1,c0:full,c1:(720,430,1.4),k0:(1000,640),k1:(705,385),click:true,rings:[R(485.5,341,440,79.5),R(485.5,436.5,440,79.5)])],
 "login":[Seg(img:"login",a:0,b:0.38,c0:(720,470,1.25),c1:(720,480,1.4),k0:(800,620),k1:(640,435),click:true,rings:[R(530,407,380,47),R(530,468,380,47)]),
          Seg(img:"login2",a:0.38,b:1,c0:(720,480,1.4),c1:(720,480,1.42),k0:(640,435),k1:(720,577),click:true)],
 "levels":[Seg(img:"levels",a:0,b:1,c0:full,c1:(720,330,1.25),k0:(1000,330),k1:(440,320),click:true,rings:[R(311,214,258,190),R(591,214,258,190),R(871,214,258,190)])],
 "list":[Seg(img:"list",a:0,b:1,c0:full,c1:(720,420,1.1),k0:(500,480),k1:(847,345),click:true)],
 "start":[Seg(img:"start",a:0,b:1,c0:(720,405,1.1),c1:(720,405,1.35),k0:(860,620),k1:(720,434),click:true,rings:[R(517.0,396.5,406.0,67.2),R(517.0,474.8,406.0,67.2)])],
 "run":[Seg(img:"run0",a:0,b:0.5,c0:full,c1:full,k0:(330,330),k1:(400,560)),
        Seg(img:"run1",a:0.5,b:1,c0:full,c1:(800,405,1.08),k0:(820,310),k1:(850,600))],
 "score":[Seg(img:"run1",a:0,b:0.36,c0:full,c1:full,k0:(900,400),k1:(1214,32),click:true,rings:[R(1146,12,137,39)]),
          Seg(img:"score2",a:0.36,b:1,c0:full,c1:(1000,540,1.3),rings:[R(985,316,200,48)])],
 "hub":[Seg(img:"home",a:0,b:0.45,c0:full,c1:(800,300,1.3),k0:(900,420),k1:(848,46),click:true,rings:[R(756.5,27,182.5,35)]),
        Seg(img:"hub",a:0.45,b:1,c0:full,c1:(720,480,1.2),k0:(848,200),k1:(434,520),click:true)],
 "sect":[Seg(img:"sect",a:0,b:0.5,c0:full,c1:(720,640,1),k0:(640,500),k1:(560,700)),
         Seg(img:"quiz1",a:0.5,b:1,c0:full,c1:(720,400,1.12),k0:(700,520),k1:(800,364),click:true)],
 "word":[Seg(img:"home",a:0,b:1,c0:full,c1:(1107,540,1.45),rings:[R(971.5,320,272,358)])],
 "outro":[Seg(img:"home",a:0,b:1,c0:(720,405,1.04),c1:full)],
]
var imgs: [String:CGImage] = [:]
for s in scenes.values { for g in s where imgs[g.img] == nil {
  let src = CGImageSourceCreateWithURL(URL(fileURLWithPath:"shots/\(g.img).png") as CFURL, nil)!
  let im = CGImageSourceCreateImageAtIndex(src,0,nil)!
  let c = CGContext(data:nil,width:im.width,height:im.height,bitsPerComponent:8,bytesPerRow:0,space:CGColorSpace(name:CGColorSpace.sRGB)!,bitmapInfo:CGImageAlphaInfo.noneSkipFirst.rawValue|CGBitmapInfo.byteOrder32Little.rawValue)!
  c.draw(im,in:CGRect(x:0,y:0,width:im.width,height:im.height)); imgs[g.img] = c.makeImage()! } }
let big = CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(URL(fileURLWithPath:"biglogo.png") as CFURL,nil)!,0,nil)!
let HEAD = 1.6, TAIL = 1.8
let logo = imgs["login"]!.cropping(to: CGRect(x:1370,y:410,width:140,height:145))!
let PAD = 0.12, GAP = 0.18   // silence before / after each voice line
var starts: [Double] = []; var T = HEAD
for v in voice { starts.append(T); T += v.d + PAD + GAP + (v.k == "outro" ? 0.3 : v.k == "score" ? 0.6 : 0) }
let END = T; T += TAIL
func ease(_ x: Double) -> Double { let t = min(max(x,0),1); return t*t*(3-2*t) }
func col(_ h: Int,_ a: CGFloat = 1) -> NSColor { NSColor(srgbRed:CGFloat(h>>16&255)/255,green:CGFloat(h>>8&255)/255,blue:CGFloat(h&255)/255,alpha:a) }
func text(_ s: String,_ size: CGFloat,_ w: NSFont.Weight,_ c: NSColor) -> NSAttributedString {
  let p = NSMutableParagraphStyle(); p.alignment = .center; p.lineSpacing = 5
  return NSAttributedString(string:s,attributes:[.font:NSFont.systemFont(ofSize:size,weight:w),.foregroundColor:c,.paragraphStyle:p]) }
func drawSeg(_ g: Seg,_ u: Double,_ ctx: CGContext,_ dur: Double) {
  let im = imgs[g.img]!, ih = Double(im.height)*1440/Double(im.width), e = ease(u/0.8)
  let z = g.c0.2+(g.c1.2-g.c0.2)*e, s = 1920.0/1440*z, vw = 1440/z, vh = 810/z
  let cx = min(max(g.c0.0+(g.c1.0-g.c0.0)*e,vw/2),1440-vw/2), cy = min(max(g.c0.1+(g.c1.1-g.c0.1)*e,vh/2),ih-vh/2)
  let ox = -(cx-vw/2)*s, oy = -(cy-vh/2)*s
  ctx.saveGState(); ctx.translateBy(x:ox,y:oy+ih*s); ctx.scaleBy(x:1,y:-1); ctx.interpolationQuality = .high
  ctx.draw(im,in:CGRect(x:0,y:0,width:1440*s,height:ih*s)); ctx.restoreGState()
  func pt(_ p: P) -> CGPoint { CGPoint(x:ox+p.0*s,y:oy+p.1*s) }
  let ra = ease((u-0.25)/0.12)
  for r in g.rings where ra > 0 {
    let q = CGRect(x:ox+r.minX*s,y:oy+r.minY*s,width:r.width*s,height:r.height*s).insetBy(dx:-9,dy:-9)
    let b = NSBezierPath(roundedRect:q,xRadius:22,yRadius:22); b.lineWidth = 6; col(0xFFC400,ra).setStroke(); b.stroke() }
  if let a = g.k0, let b = g.k1 {
    let m = ease((u-0.12)/0.6), p = pt((a.0+(b.0-a.0)*m,a.1+(b.1-a.1)*m))
    if g.click { let c = (u-0.78)*dur/0.5; if c > 0 && c < 1 { let r = 16+50*c
      col(0xFF6A00,(1-c)*0.75).setStroke(); let o = NSBezierPath(ovalIn:CGRect(x:p.x-r,y:p.y-r,width:2*r,height:2*r)); o.lineWidth = 8; o.stroke() } }
    let k = NSBezierPath(); let q: [(CGFloat,CGFloat)] = [(0,0),(0,17),(4,13.4),(6.6,19.4),(9.3,18.2),(6.7,12.4),(12,12.2)]
    for (i,v) in q.enumerated() { let d = CGPoint(x:p.x+v.0*2.7,y:p.y+v.1*2.7); i==0 ? k.move(to:d) : k.line(to:d) }; k.close()
    ctx.saveGState(); ctx.setShadow(offset:CGSize(width:0,height:-3),blur:8,color:col(0,0.45).cgColor); NSColor.black.setFill(); k.fill(); ctx.restoreGState()
    k.lineWidth = 3; k.lineJoinStyle = .round; NSColor.white.setStroke(); k.stroke() } }
func render(_ t: Double,_ ctx: CGContext) {
  NSGraphicsContext.saveGraphicsState(); ctx.saveGState(); ctx.translateBy(x:0,y:CGFloat(FH)); ctx.scaleBy(x:1,y:-1)
  NSGraphicsContext.current = NSGraphicsContext(cgContext:ctx,flipped:true)
  let i = starts.lastIndex { $0 <= t } ?? 0, v = voice[i], len = (i+1<starts.count ? starts[i+1] : END)-starts[i], f = min(max((t-starts[i])/len,0),1)
  let sg = scenes[v.k]!, j = sg.firstIndex { f < $0.b } ?? sg.count-1, g = sg[j]
  let since = (f-g.a)*len, gd = (g.b-g.a)*len
  if since < 0.18 && (j>0 || i>0) { let pk = j>0 ? sg[j-1] : scenes[voice[i-1].k]!.last!; drawSeg(pk,1,ctx,0.01)
    ctx.saveGState(); ctx.setAlpha(ease(since/0.18)); ctx.beginTransparencyLayer(auxiliaryInfo:nil); drawSeg(g,(f-g.a)/(g.b-g.a),ctx,gd); ctx.endTransparencyLayer(); ctx.restoreGState()
  } else { drawSeg(g,(f-g.a)/(g.b-g.a),ctx,gd) }
  if v.k == "intro" || v.k == "outro" {
    let a = v.k == "intro" ? 1-ease((f-0.93)/0.07) : ease(since/0.5)
    ctx.saveGState(); ctx.setAlpha(a); ctx.beginTransparencyLayer(auxiliaryInfo:nil)
    col(0x0A3325,0.72).setFill(); CGRect(x:0,y:0,width:FW,height:FH).fill()
    let card = CGRect(x:310,y:215,width:1300,height:560); NSColor.white.setFill(); NSBezierPath(roundedRect:card,xRadius:40,yRadius:40).fill()
    ctx.saveGState(); ctx.translateBy(x:890,y:265+145); ctx.scaleBy(x:1,y:-1); ctx.draw(logo,in:CGRect(x:0,y:0,width:140,height:145)); ctx.restoreGState()
    let L: [(String,CGFloat,NSFont.Weight,Int,CGFloat)] = v.k == "intro" ?
      [("Reading Practice & Important Knowledge",58,.bold,0x0F5132,445),("Hướng dẫn luyện Reading và ôn tập kiến thức",42,.medium,0x1A5BD8,540),("ggacademy.edu.vn",40,.semibold,0x444444,650)] :
      [("ggacademy.edu.vn",92,.bold,0x0F5132,440),("IELTS Reading  ·  TOEIC Reading",42,.semibold,0x1A5BD8,580),("Kiến thức Quan trọng  ·  Word of the Day",42,.semibold,0x1A5BD8,645)]
    for l in L { text(l.0,l.1,l.2,col(l.3)).draw(in:CGRect(x:card.minX+20,y:l.4,width:card.width-40,height:l.1*1.5)) }
    ctx.endTransparencyLayer(); ctx.restoreGState() }
  // TikTok-style captions: short phrase, spoken word highlighted
  let vt = t-starts[i]-PAD, cs = subs[v.k]!, ci = cs.lastIndex { $0.s <= vt+0.05 } ?? 0, ph = cs[ci], wi = ph.w.lastIndex { $0.s <= vt+0.03 } ?? 0
  if t >= HEAD-0.05 && t < END {
    let font = { () -> NSFont in let f = NSFont.systemFont(ofSize:76,weight:.black); return NSFont(descriptor:f.fontDescriptor.withDesign(.rounded) ?? f.fontDescriptor,size:76) ?? f }()
    let ws = ph.w.map { NSAttributedString(string:$0.t,attributes:[.font:font]).size().width }, gap = 24.0, tw = ws.reduce(0,+)+gap*Double(ws.count-1)
    let age = vt-ph.s, pop = ci == 0 && age < 0 ? 1 : 0.86+0.14*ease(age/0.12), y0 = 900.0
    ctx.saveGState(); ctx.translateBy(x:960,y:y0+46); ctx.scaleBy(x:pop,y:pop); ctx.translateBy(x:-960,y:-(y0+46))
    var x = 960-tw/2
    for (q,w) in ph.w.enumerated() { let on = q == wi && vt >= w.s-0.03
      if on { col(0x12A150).setFill(); NSBezierPath(roundedRect:CGRect(x:x-15,y:y0-3,width:ws[q]+30,height:98),xRadius:22,yRadius:22).fill() }
      let o = NSAttributedString(string:w.t,attributes:[.font:font,.strokeColor:NSColor.black,.strokeWidth:on ? 0 : 22,.foregroundColor:NSColor.black])
      if !on { ctx.saveGState(); ctx.setLineJoin(.round); ctx.setShadow(offset:CGSize(width:0,height:-4),blur:10,color:col(0,0.5).cgColor); o.draw(at:CGPoint(x:x,y:y0)); ctx.restoreGState() }
      NSAttributedString(string:w.t,attributes:[.font:font,.foregroundColor:q < wi || on ? (on ? NSColor.white : col(0xFFE14D)) : NSColor.white]).draw(at:CGPoint(x:x,y:y0)); x += ws[q]+gap }
    ctx.restoreGState()
    if let n = steps[v.k] { let s = text("Bước \(n)",36,.bold,col(0x222222)), w = s.size().width+52, r = CGRect(x:(1920-w)/2,y:y0-80,width:w,height:58)
      col(0xFFC400).setFill(); NSBezierPath(roundedRect:r,xRadius:29,yRadius:29).fill(); s.draw(in:CGRect(x:r.minX,y:r.minY+7,width:w,height:48)) } }
  let la = max(1-ease((t-HEAD+0.3)/0.3), ease((t-END)/0.3))
  if la > 0 { let lt = t < HEAD ? t : t-END, k = 0.82+0.18*ease(lt/0.6)+0.02*lt, h = 470*k, w = h*Double(big.width)/Double(big.height)
    ctx.saveGState(); ctx.setAlpha(la); ctx.beginTransparencyLayer(auxiliaryInfo:nil); NSColor.white.setFill(); CGRect(x:0,y:0,width:FW,height:FH).fill()
    ctx.saveGState(); ctx.setAlpha(ease(lt/0.35)); ctx.interpolationQuality = .high; ctx.translateBy(x:960-w/2,y:435+h/2); ctx.scaleBy(x:1,y:-1); ctx.draw(big,in:CGRect(x:0,y:0,width:w,height:h)); ctx.restoreGState()
    text("GG Academy",84,.bold,col(0x114E3B,ease((lt-0.2)/0.35))).draw(in:CGRect(x:0,y:735,width:1920,height:120))
    ctx.endTransparencyLayer(); ctx.restoreGState() }
  let fade = max(0,1-(T-t)/0.35); if fade > 0 { NSColor.black.withAlphaComponent(fade).setFill(); CGRect(x:0,y:0,width:FW,height:FH).fill() }
  ctx.restoreGState(); NSGraphicsContext.restoreGraphicsState() }
let cs = CGColorSpace(name:CGColorSpace.sRGB)!, bi = CGImageAlphaInfo.premultipliedFirst.rawValue|CGBitmapInfo.byteOrder32Little.rawValue
let out = URL(fileURLWithPath:CommandLine.arguments[1])
if CommandLine.arguments.count > 2 {   // stills: last moment + middle of every scene
  for (i,v) in voice.enumerated() { let len = (i+1<starts.count ? starts[i+1] : END)-starts[i]
    for (n,f) in [("a",0.33),("b",0.86)] { let c = CGContext(data:nil,width:FW,height:FH,bitsPerComponent:8,bytesPerRow:0,space:cs,bitmapInfo:bi)!
      render(starts[i]+len*f,c); try! NSBitmapImageRep(cgImage:c.makeImage()!).representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:String(format:"stills/%02d%@_%@.png",i,n,v.k))) } }
  print("total",T); exit(0) }
try? FileManager.default.removeItem(at:out)
// audio: every line decoded and placed on one 48k mono track
let af = AVAudioFormat(commonFormat:.pcmFormatFloat32,sampleRate:48000,channels:1,interleaved:false)!
let total = AVAudioFrameCount(T*48000), mix = AVAudioPCMBuffer(pcmFormat:af,frameCapacity:total)!; mix.frameLength = total
memset(mix.floatChannelData![0],0,Int(total)*4)
for (i,v) in voice.enumerated() {
  let u = ["mp3","aiff"].map { URL(fileURLWithPath:"\(ProcessInfo.processInfo.environment["VO"]!)/\(v.k).\($0)") }.first { FileManager.default.fileExists(atPath:$0.path) }!
  let f = try! AVAudioFile(forReading:u), ib = AVAudioPCMBuffer(pcmFormat:f.processingFormat,frameCapacity:AVAudioFrameCount(f.length))!; try! f.read(into:ib)
  let cv = AVAudioConverter(from:f.processingFormat,to:af)!, ob = AVAudioPCMBuffer(pcmFormat:af,frameCapacity:AVAudioFrameCount(v.d*48000)+9600)!
  var fed = false; cv.convert(to:ob,error:nil) { _,st in if fed { st.pointee = .endOfStream; return nil }; fed = true; st.pointee = .haveData; return ib }
  let off = Int((starts[i]+PAD)*48000); for n in 0..<Int(ob.frameLength) where off+n < Int(total) { mix.floatChannelData![0][off+n] += ob.floatChannelData![0][n] } }
var pk: Float = 0.001; for n in 0..<Int(total) { pk = max(pk,abs(mix.floatChannelData![0][n])) }
for n in 0..<Int(total) { mix.floatChannelData![0][n] *= 0.89/pk }
let st = AVAudioFormat(commonFormat:.pcmFormatFloat32,sampleRate:48000,channels:2,interleaved:false)!, mx = AVAudioPCMBuffer(pcmFormat:st,frameCapacity:total)!; mx.frameLength = total
do { let mus = makeMusic(T,HEAD,END), mb = AVAudioPCMBuffer(pcmFormat:st,frameCapacity:AVAudioFrameCount(mus[0].count))!; mb.frameLength = AVAudioFrameCount(mus[0].count)
  for c in 0..<2 { for n in 0..<mus[c].count { mb.floatChannelData![c][n] = mus[c][n] } }
  let V = mix.floatChannelData![0]; var ve = 0.0, vn = 0.0, me = 0.0
  for n in 0..<Int(total) { let x = Double(V[n]); if abs(x) > 0.01 { ve += x*x; vn += 1 } }
  for n in 0..<Int(mb.frameLength) { let x = Double(mb.floatChannelData![0][n]); me += x*x }
  let vr = (ve/vn).squareRoot(), mr = (me/Double(mb.frameLength)).squareRoot(), low = vr*0.16/mr, hi = vr*0.75/mr   // under the voice: about -16 dB
  print("voice rms",vr,"music rms",mr,"gains",low,hi,"music s",Double(mb.frameLength)/48000,"T",T)
  var g = 0.0
  for n in 0..<Int(total) { let t = Double(n)/48000, want = (t < HEAD-0.25 || t > END-0.25) ? hi : low
    g += (want-g)*(want > g ? 1.0/9600 : 1.0/7200); let fo = min(1,max(0,(T-t)/1.3))
    for c in 0..<2 { let m = n < Int(mb.frameLength) ? Double(mb.floatChannelData![c][n]) : 0; mx.floatChannelData![c][n] = Float(max(-0.98,min(0.98,Double(V[n])+m*g*fo))) } } }
do { let w = try! AVAudioFile(forWriting:URL(fileURLWithPath:"mix.wav"),settings:[AVFormatIDKey:kAudioFormatLinearPCM,AVSampleRateKey:48000,AVNumberOfChannelsKey:2,AVLinearPCMBitDepthKey:16],commonFormat:.pcmFormatFloat32,interleaved:false); try! w.write(from:mx) }
let wr = try! AVAssetWriter(outputURL:out,fileType:.mp4); wr.shouldOptimizeForNetworkUse = true
let vi = AVAssetWriterInput(mediaType:.video,outputSettings:[AVVideoCodecKey:AVVideoCodecType.h264,AVVideoWidthKey:FW,AVVideoHeightKey:FH,AVVideoCompressionPropertiesKey:[AVVideoAverageBitRateKey:6_000_000,AVVideoProfileLevelKey:AVVideoProfileLevelH264HighAutoLevel]])
let ad = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput:vi,sourcePixelBufferAttributes:[kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_32BGRA,kCVPixelBufferWidthKey as String:FW,kCVPixelBufferHeightKey as String:FH])
let ai = AVAssetWriterInput(mediaType:.audio,outputSettings:[AVFormatIDKey:kAudioFormatMPEG4AAC,AVSampleRateKey:48000,AVNumberOfChannelsKey:2,AVEncoderBitRateKey:192000])
wr.add(vi); wr.add(ai); 
let rd = try! AVAssetReader(asset:AVURLAsset(url:URL(fileURLWithPath:"mix.wav"))), tr = rd.asset.tracks(withMediaType:.audio)[0]
let ro = AVAssetReaderTrackOutput(track:tr,outputSettings:[AVFormatIDKey:kAudioFormatLinearPCM,AVLinearPCMBitDepthKey:16,AVLinearPCMIsFloatKey:false,AVLinearPCMIsBigEndianKey:false,AVLinearPCMIsNonInterleaved:false]); rd.add(ro); rd.startReading()
wr.startWriting(); wr.startSession(atSourceTime:.zero)
let gq = DispatchGroup(); gq.enter()
ai.requestMediaDataWhenReady(on:DispatchQueue(label:"a")) { while ai.isReadyForMoreMediaData { if let b = ro.copyNextSampleBuffer() { ai.append(b) } else { ai.markAsFinished(); gq.leave(); return } } }
let N = Int(T*Double(FPS))
for n in 0..<N { autoreleasepool {
  while !vi.isReadyForMoreMediaData { usleep(2000) }
  var pb: CVPixelBuffer?; CVPixelBufferPoolCreatePixelBuffer(nil,ad.pixelBufferPool!,&pb); CVPixelBufferLockBaseAddress(pb!,[])
  let c = CGContext(data:CVPixelBufferGetBaseAddress(pb!),width:FW,height:FH,bitsPerComponent:8,bytesPerRow:CVPixelBufferGetBytesPerRow(pb!),space:cs,bitmapInfo:bi)!
  render(Double(n)/Double(FPS),c); CVPixelBufferUnlockBaseAddress(pb!,[]); ad.append(pb!,withPresentationTime:CMTime(value:CMTimeValue(n),timescale:CMTimeScale(FPS))) } }
vi.markAsFinished(); gq.wait(); let d = DispatchSemaphore(value:0); wr.finishWriting { d.signal() }; d.wait()
print("done",T,wr.status.rawValue,wr.error as Any)
