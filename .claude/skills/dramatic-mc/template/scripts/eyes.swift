import Foundation
import Vision
import AppKit

// usage: swift eyes.swift <dir with NNNN.png frames> > eyes.tsv
// prints: frameIndex  eyeMidX  eyeMidY  faceW   (normalised, origin top-left) or "-" when no face
let dir = CommandLine.arguments[1]
let files = try! FileManager.default.contentsOfDirectory(atPath: dir).filter { $0.hasSuffix(".png") }.sorted()
for (i, f) in files.enumerated() {
    guard let img = NSImage(contentsOfFile: dir + "/" + f),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { print("\(i)\t-"); continue }
    let req = VNDetectFaceLandmarksRequest()
    let h = VNImageRequestHandler(cgImage: cg, options: [:])
    try? h.perform([req])
    guard let obs = (req.results as? [VNFaceObservation])?.max(by: { $0.boundingBox.width < $1.boundingBox.width }),
          let le = obs.landmarks?.leftEye, let re = obs.landmarks?.rightEye else { print("\(i)\t-"); continue }
    let bb = obs.boundingBox
    func mid(_ r: VNFaceLandmarkRegion2D) -> (Double, Double) {
        var sx = 0.0, sy = 0.0
        for p in r.normalizedPoints { sx += Double(p.x); sy += Double(p.y) }
        let n = Double(r.pointCount)
        // landmark points are relative to the face bounding box
        let x = Double(bb.origin.x) + (sx / n) * Double(bb.width)
        let y = Double(bb.origin.y) + (sy / n) * Double(bb.height)
        return (x, 1.0 - y)
    }
    let a = mid(le), b = mid(re)
    print(String(format: "%d\t%.4f\t%.4f\t%.4f", i, (a.0 + b.0) / 2, (a.1 + b.1) / 2, Double(bb.width)))
}
