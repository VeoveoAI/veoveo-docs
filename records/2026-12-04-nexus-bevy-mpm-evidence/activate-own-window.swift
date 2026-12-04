import AppKit
import CoreGraphics
import Foundation
let pid = pid_t(CommandLine.arguments[1])!
let app = NSRunningApplication(processIdentifier: pid)
print("pid=\(pid) app_found=\(app != nil) activation_policy=\(app?.activationPolicy.rawValue ?? -99) is_active=\(app?.isActive ?? false) is_hidden=\(app?.isHidden ?? false)")
let before = (CGWindowListCopyWindowInfo([.optionAll, .excludeDesktopElements], kCGNullWindowID) as? [[String: Any]] ?? []).filter { ($0["kCGWindowOwnerPID"] as? Int) == Int(pid) }
for w in before { print("before=\(w)") }
if let app { print("activate_result=\(app.activate(options: [.activateAllWindows]))") }
RunLoop.current.run(until: Date().addingTimeInterval(0.2))
let after = (CGWindowListCopyWindowInfo([.optionAll, .excludeDesktopElements], kCGNullWindowID) as? [[String: Any]] ?? []).filter { ($0["kCGWindowOwnerPID"] as? Int) == Int(pid) }
for w in after { print("after=\(w)") }
