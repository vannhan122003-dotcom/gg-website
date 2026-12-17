import AppKit
import WebKit
// shoot config.json : [{name,url,h,wait,js,wait2,rects:{k:jsExpr}}] -> shots/name.png + shots/name.json
let app = NSApplication.shared; app.setActivationPolicy(.prohibited)
let cfgs = try! JSONSerialization.jsonObject(with: Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[1]))) as! [[String:Any]]
let W: CGFloat = 1440
@MainActor func pause(_ s: Double) async { try? await Task.sleep(nanoseconds: UInt64(s*1e9)) }
Task { @MainActor in
  for c in cfgs {
    let name = c["name"] as! String, h = CGFloat((c["h"] as? Double) ?? 810)
    let win = NSWindow(contentRect: NSRect(x: -9000, y: 0, width: W, height: h), styleMask: [.borderless], backing: .buffered, defer: false)
    let cf = WKWebViewConfiguration(); cf.websiteDataStore = .nonPersistent()
    let wv = WKWebView(frame: NSRect(x: 0, y: 0, width: W, height: h), configuration: cf)
    wv.customUserAgent = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15"
    win.contentView = wv; win.orderBack(nil)
    let u = c["url"] as! String
    if u.hasPrefix("/") { wv.loadFileURL(URL(fileURLWithPath: u), allowingReadAccessTo: URL(fileURLWithPath: "/private/tmp/claude-501/s/610653496068/scratchpad")) } else { wv.load(URLRequest(url: URL(string: u)!)) }
    await pause((c["wait"] as? Double) ?? 7)
    do { _ = try await wv.callAsyncJavaScript((c["js"] as? String ?? "") + ";return 1", arguments: [:], in: nil, contentWorld: .page) } catch { print(name, "JS", error) }
    await pause((c["wait2"] as? Double) ?? 2)
    var out: [String:Any] = [:]
    for (k, e) in (c["rects"] as? [String:String] ?? [:]) {
      let r = try? await wv.callAsyncJavaScript("var e=(\(e)); if(!e) return null; var r=e.getBoundingClientRect(); return [r.left,r.top,r.width,r.height]", arguments: [:], in: nil, contentWorld: .page)
      out[k] = r ?? NSNull()
    }
    let sc = WKSnapshotConfiguration(); sc.rect = NSRect(x: 0, y: 0, width: W, height: h); sc.snapshotWidth = NSNumber(value: Double(W) * 2 / Double(win.backingScaleFactor))
    if let img = try? await wv.takeSnapshot(configuration: sc), let t = img.tiffRepresentation, let rep = NSBitmapImageRep(data: t) {
      try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "shots/\(name).png"))
    }
    try! JSONSerialization.data(withJSONObject: out).write(to: URL(fileURLWithPath: "shots/\(name).json"))
    print(name, out); win.orderOut(nil)
  }
  exit(0)
}
app.run()
