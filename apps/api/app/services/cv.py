"""Computer vision: dHash, block SSIM, ORB+RANSAC homography alignment
(OpenCV when importable), phase-correlation fallback. Poor alignment
returns an inconclusive verdict instead of inventing change."""
import io
import numpy as np
from PIL import Image

try:
    import cv2  # opencv-python-headless, optional
except Exception:  # pragma: no cover
    cv2 = None

def load_gray(data: bytes, size=(512, 384)) -> np.ndarray:
    img = Image.open(io.BytesIO(data)).convert("L").resize(size)
    return np.asarray(img, dtype=np.float64)

def load_rgb(data: bytes, size=(512, 384)) -> np.ndarray:
    img = Image.open(io.BytesIO(data)).convert("RGB").resize(size)
    return np.asarray(img)

def dhash(data: bytes) -> str:
    img = Image.open(io.BytesIO(data)).convert("L").resize((9, 8))
    a = np.asarray(img, dtype=np.int16)
    bits = (a[:, 1:] > a[:, :-1]).flatten()
    val = 0
    for b in bits:
        val = (val << 1) | int(b)
    return f"{val:016x}"

def hamming(h1: str, h2: str) -> int:
    try:
        return bin(int(h1, 16) ^ int(h2, 16)).count("1")
    except Exception:
        return 64

def image_stats(data: bytes) -> dict:
    img = Image.open(io.BytesIO(data)).convert("RGB")
    w, h = img.size
    small = np.asarray(img.resize((128, 96)), dtype=np.float64)
    gray = small.mean(axis=2)
    sharpness = float(np.var(np.diff(gray, axis=1)) + np.var(np.diff(gray, axis=0)))
    green_frac = float(np.mean((small[:, :, 1] > small[:, :, 0] + 15) &
                               (small[:, :, 1] > small[:, :, 2] + 10)))
    return {"width": w, "height": h, "brightness": float(gray.mean()),
            "sharpness": sharpness, "green_fraction": green_frac}

def evidence_quality(data: bytes) -> float:
    s = image_stats(data)
    q = 0.35
    if min(s["width"], s["height"]) >= 480: q += 0.25
    if s["sharpness"] > 60: q += 0.25
    elif s["sharpness"] > 20: q += 0.12
    if 40 < s["brightness"] < 220: q += 0.15
    return round(min(1.0, q), 2)

def block_ssim(a: np.ndarray, b: np.ndarray, block=32) -> float:
    """Mean SSIM over blocks (standard constants, 8-bit dynamic range)."""
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    vals = []
    for y in range(0, a.shape[0] - block + 1, block):
        for x in range(0, a.shape[1] - block + 1, block):
            pa, pb = a[y:y+block, x:x+block], b[y:y+block, x:x+block]
            ma, mb = pa.mean(), pb.mean()
            va, vb = pa.var(), pb.var()
            cov = float(np.mean((pa - ma) * (pb - mb)))
            vals.append(((2*ma*mb + c1) * (2*cov + c2)) /
                        ((ma*ma + mb*mb + c1) * (va + vb + c2)))
    return float(np.clip(np.mean(vals), -1, 1)) if vals else 0.0

def _phase_correlation(a, b):
    fa, fb = np.fft.fft2(a - a.mean()), np.fft.fft2(b - b.mean())
    cross = fa * np.conj(fb)
    cross /= (np.abs(cross) + 1e-9)
    corr = np.real(np.fft.ifft2(cross))
    peak = float(corr.max())
    return peak  # ~1 for identical, low for unrelated

def _align_orb(base_gray, cur_gray):
    """Returns (aligned_current_gray, quality 0-1, method) or (None, q, method)."""
    orb = cv2.ORB_create(nfeatures=800)
    kp1, des1 = orb.detectAndCompute(base_gray.astype(np.uint8), None)
    kp2, des2 = orb.detectAndCompute(cur_gray.astype(np.uint8), None)
    if des1 is None or des2 is None or len(kp1) < 12 or len(kp2) < 12:
        return None, 0.0, "orb_insufficient_keypoints", None
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = sorted(bf.match(des1, des2), key=lambda m: m.distance)
    good = [m for m in matches if m.distance < 55]
    if len(good) < 12:
        return None, round(min(0.3, len(good) / 40), 3), "orb_insufficient_matches", None
    src = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
    dst = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
    H, mask = cv2.findHomography(src, dst, cv2.RANSAC, 5.0)
    if H is None or mask is None:
        return None, 0.1, "orb_homography_failed", None
    inliers = int(mask.sum())
    quality = round(min(1.0, (inliers / max(len(good), 1)) * 0.7 +
                        min(1.0, inliers / 60) * 0.3), 3)
    h, w = base_gray.shape
    warped = cv2.warpPerspective(cur_gray.astype(np.uint8), H, (w, h))
    return warped.astype(np.float64), quality, "orb_ransac_homography", H

def compare_images(baseline: bytes, current: bytes) -> dict:
    """Core comparison. Returns dict incl. diff overlay PNG bytes."""
    base = load_gray(baseline)
    cur = load_gray(current)
    limitations = ["Lighting, weather, season and viewpoint differences can "
                   "create pixel differences that are not physical damage."]
    if cv2 is not None:
        aligned, quality, method, homography = _align_orb(base, cur)
    else:
        peak = _phase_correlation(base, cur)
        sim = 1 - hamming(dhash(baseline), dhash(current)) / 64
        quality = round(float(np.clip(0.5 * peak + 0.5 * sim, 0, 1)), 3)
        aligned, method, homography = (cur if quality >= 0.35 else None), "phase_correlation_fallback", None
    if aligned is None or quality < 0.35:
        return {"alignment_quality": float(quality), "ssim": None,
                "verdict": "inconclusive", "change_regions": [],
                "method": method,
                "summary_en": "Images could not be aligned reliably, so no change conclusion is drawn. Retake from the same viewpoint as the baseline.",
                "summary_hi": "तस्वीरों को विश्वसनीय रूप से संरेखित नहीं किया जा सका, इसलिए बदलाव का कोई निष्कर्ष नहीं निकाला गया है। कृपया आधार तस्वीर के समान दृष्टिकोण से फिर से तस्वीर लें।",
                "limitations": limitations + [f"Alignment method: {method}; quality below 0.35 threshold."],
                "diff_png": None}
    ssim = round(max(0.0, block_ssim(base, aligned)), 4)
    base_rgb = load_rgb(baseline).astype(np.float64)
    cur_rgb = load_rgb(current)
    if homography is not None and cv2 is not None:
        cur_rgb = cv2.warpPerspective(cur_rgb, homography, (base_rgb.shape[1], base_rgb.shape[0]))
    color_diff = np.abs(base_rgb - cur_rgb.astype(np.float64)).max(axis=2)
    diff = np.maximum(np.abs(base - aligned), color_diff)
    mask = diff > 38
    diff_frac = float(mask.mean())
    # change regions on a 16x12 grid
    regions, gh, gw = [], 12, 16
    cell_h, cell_w = mask.shape[0] // gh, mask.shape[1] // gw
    for gy in range(gh):
        for gx in range(gw):
            cell = mask[gy*cell_h:(gy+1)*cell_h, gx*cell_w:(gx+1)*cell_w]
            if cell.mean() > 0.20:
                regions.append({"x": round(gx/gw, 3), "y": round(gy/gh, 3),
                                "w": round(1/gw, 3), "h": round(1/gh, 3),
                                "_d": float(cell.mean())})
    regions = sorted(regions, key=lambda r: -r["_d"])[:12]
    for r in regions: r.pop("_d")
    if ssim >= 0.92 and diff_frac < 0.02:
        verdict = "no_significant_change"
        summary_en = f"Aligned comparison (SSIM {ssim:.2f}) shows no significant visible change."
        summary_hi = f"संरेखित तुलना (SSIM {ssim:.2f}) में कोई महत्वपूर्ण दृश्य बदलाव नहीं दिखा।"
    else:
        verdict = "change_detected"
        summary_en = (f"Aligned comparison (SSIM {ssim:.2f}) shows visible differences in "
                      f"{len(regions)} region(s); human review must decide whether this is "
                      "damage, cleaning, or lighting/viewpoint variation.")
        summary_hi = (f"संरेखित तुलना (SSIM {ssim:.2f}) में {len(regions)} क्षेत्र(ों) में दृश्य अंतर दिखा; "
                      "यह क्षति, सफाई या प्रकाश/दृष्टिकोण का अंतर है, यह मानव समीक्षा से तय होगा।")
    overlay = load_rgb(current).astype(np.float64)
    overlay[mask] = overlay[mask] * 0.35 + np.array([182, 62, 56]) * 0.65
    buf = io.BytesIO()
    Image.fromarray(np.clip(overlay, 0, 255).astype(np.uint8)).save(buf, "PNG")
    return {"alignment_quality": float(quality), "ssim": ssim, "verdict": verdict,
            "change_regions": regions, "method": method,
            "summary_en": summary_en, "summary_hi": summary_hi,
            "limitations": limitations + [f"Alignment method: {method}."],
            "diff_png": buf.getvalue()}
