import AVFoundation
import AppKit
let a=AVURLAsset(url:URL(fileURLWithPath:"hoaimy.mp4")); let d=a.duration.seconds
for t in a.tracks { print(t.mediaType.rawValue,t.naturalSize,t.timeRange.duration.seconds) }
let g=AVAssetImageGenerator(asset:a); g.requestedTimeToleranceBefore = .zero; g.requestedTimeToleranceAfter = .zero
for i in 0..<8 { let c=try! g.copyCGImage(at:CMTime(seconds:[0.5,1.2,1.5,2.5,d-2.2,d-1.6,d-1.0,d-0.5][i],preferredTimescale:600),actualTime:nil); try! NSBitmapImageRep(cgImage:c).representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:String(format:"stills/f%02d.png",i))) }
