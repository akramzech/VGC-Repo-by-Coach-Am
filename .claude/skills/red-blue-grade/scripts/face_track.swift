import Foundation
import AVFoundation
import Vision
import CoreImage
// usage: face_track <video> <out.json>   -> face boxes every 0.2 s in top-left pixel coords
let args = CommandLine.arguments
let asset = AVURLAsset(url: URL(fileURLWithPath: args[1]))
let gen = AVAssetImageGenerator(asset: asset)
gen.appliesPreferredTrackTransform = true
gen.requestedTimeToleranceBefore = .zero; gen.requestedTimeToleranceAfter = .zero
let dur = CMTimeGetSeconds(asset.duration)
var out: [[String: Any]] = []
var t = 0.0
while t < dur {
    if let cg = try? gen.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) {
        let req = VNDetectFaceRectanglesRequest()
        let h = VNImageRequestHandler(cgImage: cg, options: [:])
        try? h.perform([req])
        let W = Double(cg.width), H = Double(cg.height)
        var rec: [String: Any] = [:]
        rec["t"] = (t * 100).rounded() / 100
        let faces: [VNFaceObservation] = req.results ?? []
        var best: VNFaceObservation? = nil
        for f in faces { if best == nil || f.boundingBox.width > best!.boundingBox.width { best = f } }
        if let f = best {
            let b = f.boundingBox
            rec["x"] = Double(b.minX) * W
            rec["y"] = (1.0 - Double(b.maxY)) * H
            rec["w"] = Double(b.width) * W
            rec["h"] = Double(b.height) * H
            rec["found"] = true
        } else { rec["found"] = false }
        out.append(rec)
    }
    t += 0.2
}
let d = try! JSONSerialization.data(withJSONObject: out)
try! d.write(to: URL(fileURLWithPath: args[2]))
print("samples", out.count)
