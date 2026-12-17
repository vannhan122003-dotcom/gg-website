import AppKit
import Vision
import CoreImage
let ci = CIImage(contentsOf: URL(fileURLWithPath:"raw.png"))!
let h = VNImageRequestHandler(ciImage: ci); let r = VNGenerateForegroundInstanceMaskRequest(); try! h.perform([r])
let o = r.results!.first!
print("instances", o.allInstances.count)
let m = CIImage(cvPixelBuffer: try! o.generateScaledMaskForImage(forInstances: o.allInstances, from: h))
let m2 = m.applyingFilter("CIMorphologyMinimum", parameters:["inputRadius":1.5]).applyingFilter("CIGaussianBlur", parameters:["inputRadius":0.7]).cropped(to: ci.extent)
let out = ci.applyingFilter("CIBlendWithMask", parameters:["inputBackgroundImage":CIImage.empty(),"inputMaskImage":m2]).cropped(to: ci.extent)
try! CIContext().writePNGRepresentation(of: out, to: URL(fileURLWithPath:"cut2.png"), format:.RGBA8, colorSpace: CGColorSpace(name:CGColorSpace.sRGB)!)
