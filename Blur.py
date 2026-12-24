import cv2
 
DEFAULT_BLUR_THRESHOLD = 100.0
 
 
def compute_blur_score(img_bgr):
    """Higher = sharper. Lower = more blurred."""
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    return float(laplacian.var())
 
 
def is_blurry(img_bgr, threshold=DEFAULT_BLUR_THRESHOLD):
    """Returns (is_blurry: bool, score: float)."""
    score = compute_blur_score(img_bgr)
    return score < threshold, score