import AppKit
import WebKit
// usage: snap URL width height out.png
let a = CommandLine.arguments
let w = CGFloat(Double(a[2])!), h = CGFloat(Double(a[3])!)
let app = NSApplication.shared
let win = NSWindow(contentRect: NSRect(x: -5000, y: 0, width: w, height: h), styleMask: [.borderless], backing: .buffered, defer: false)
let cfg = WKWebViewConfiguration(); cfg.websiteDataStore = .nonPersistent()
let wv = WKWebView(frame: NSRect(x: 0, y: 0, width: w, height: h), configuration: cfg)
wv.customUserAgent = w < 500 ? "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1" : "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15"
win.contentView = wv; win.orderBack(nil)
wv.load(URLRequest(url: URL(string: a[1])!))
DispatchQueue.main.asyncAfter(deadline: .now() + 9) {
  // force lazy images
  wv.evaluateJavaScript("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager');document.querySelectorAll('.mq__t').forEach(t=>t.style.animation='none');window.scrollTo(0,1200);var g=document.getElementById('ggs');if(g){g.style.transition='none';g.classList.add('show');}") { _, _ in
    DispatchQueue.main.asyncAfter(deadline: .now() + 4) {
      let c = WKSnapshotConfiguration(); c.rect = NSRect(x: 0, y: 0, width: w, height: h)
      wv.takeSnapshot(with: c) { img, err in
        if let img, let t = img.tiffRepresentation, let r = NSBitmapImageRep(data: t) {
          try! r.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[4]))
        } else { print(err ?? "no image") }
        exit(0)
      }
    }
  }
}
app.run()
