import AppKit
import CoreGraphics
let target=Int(CommandLine.arguments[1])!
let opts:CGWindowListOption=[.optionOnScreenOnly,.excludeDesktopElements]
for item in (CGWindowListCopyWindowInfo(opts,kCGNullWindowID) as? [[String:Any]] ?? []) {
    if (item[kCGWindowOwnerPID as String] as? Int)==target {
        print(["id":item[kCGWindowNumber as String] ?? 0,"name":item[kCGWindowName as String] ?? "","bounds":item[kCGWindowBounds as String] ?? [:],"layer":item[kCGWindowLayer as String] ?? -1])
    }
}
