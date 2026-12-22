import AVFoundation
// shift in out cents
let a = CommandLine.arguments, f = try! AVAudioFile(forReading:URL(fileURLWithPath:a[1])), fm = f.processingFormat
let e = AVAudioEngine(), p = AVAudioPlayerNode(), tp = AVAudioUnitTimePitch(); tp.pitch = Float(a[3])!; tp.rate = Float(a[4])!; tp.overlap = 16
e.attach(p); e.attach(tp); e.connect(p,to:tp,format:fm); e.connect(tp,to:e.mainMixerNode,format:fm)
try! e.enableManualRenderingMode(.offline,format:fm,maximumFrameCount:4096); try! e.start(); p.scheduleFile(f,at:nil); p.play()
let o = try! AVAudioFile(forWriting:URL(fileURLWithPath:a[2]),settings:[AVFormatIDKey:kAudioFormatLinearPCM,AVSampleRateKey:fm.sampleRate,AVNumberOfChannelsKey:fm.channelCount,AVLinearPCMBitDepthKey:16,AVLinearPCMIsBigEndianKey:true])
let b = AVAudioPCMBuffer(pcmFormat:e.manualRenderingFormat,frameCapacity:4096)!; let len = AVAudioFramePosition(Double(f.length)/Double(a[4])!)+AVAudioFramePosition(fm.sampleRate*0.15)
while e.manualRenderingSampleTime < len { let n = min(4096,AVAudioFrameCount(len-e.manualRenderingSampleTime)); if try! e.renderOffline(n,to:b) == .success { try! o.write(from:b) } }
o.close()
