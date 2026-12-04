import AppKit
import CoreGraphics
import Foundation
let pid = pid_t(CommandLine.arguments[1])!
let x0 = Double(CommandLine.arguments[2])!
let y0 = Double(CommandLine.arguments[3])!
let x1 = Double(CommandLine.arguments[4])!
let y1 = Double(CommandLine.arguments[5])!
let out = URL(fileURLWithPath: CommandLine.arguments[6])
let app = NSRunningApplication(processIdentifier: pid)
let activated = app?.activate(options: [.activateIgnoringOtherApps]) ?? false
func postKey(_ key: CGKeyCode, _ down: Bool) {
    if let e = CGEvent(keyboardEventSource: nil, virtualKey: key, keyDown: down) { e.post(tap: .cghidEventTap) }
}
func postMouse(_ type: CGEventType, _ p: CGPoint, _ button: CGMouseButton = .left, flags: CGEventFlags = []) {
    if let e = CGEvent(mouseEventSource: nil, mouseType: type, mouseCursorPosition: p, mouseButton: button) { e.flags = flags; e.post(tap: .cghidEventTap) }
}
func wall() -> UInt64 { UInt64(Date().timeIntervalSince1970 * 1_000_000) }
var rows:[[String:Any]]=[]
let p0=CGPoint(x:x0,y:y0), p1=CGPoint(x:x1,y:y1)
rows.append(["event":"activate","wall_us":wall(),"success":activated,"pid":pid])
Thread.sleep(forTimeInterval:0.7)
postKey(56,true); rows.append(["event":"shift_down","wall_us":wall()]); Thread.sleep(forTimeInterval:0.15)
postMouse(.mouseMoved,p0,.left,flags:[.maskShift]); rows.append(["event":"move_to_hit","wall_us":wall(),"x":x0,"y":y0]); Thread.sleep(forTimeInterval:0.15)
postMouse(.leftMouseDown,p0,.left,flags:[.maskShift]); rows.append(["event":"left_down","wall_us":wall()]); Thread.sleep(forTimeInterval:0.35)
postMouse(.leftMouseDragged,p1,.left,flags:[.maskShift]); rows.append(["event":"drag_move","wall_us":wall(),"x":x1,"y":y1]); Thread.sleep(forTimeInterval:1.1)
postMouse(.leftMouseUp,p1,.left,flags:[.maskShift]); rows.append(["event":"left_up","wall_us":wall()]); Thread.sleep(forTimeInterval:0.15)
postKey(56,false); rows.append(["event":"shift_up","wall_us":wall()]);
try JSONSerialization.data(withJSONObject:["pid":pid,"activated":activated,"events":rows],options:[.prettyPrinted,.sortedKeys]).write(to:out)
print(out.path)
