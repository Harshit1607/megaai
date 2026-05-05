import pytest
from app.services.detector import FaceDetector, ROIBoundingBox
from unittest.mock import MagicMock, patch

@pytest.fixture
def detector():
    return FaceDetector()

def test_roi_bounding_box_pydantic():
    roi = ROIBoundingBox(x=0.1, y=0.2, w=0.3, h=0.4)
    assert roi.x == 0.1
    assert roi.w == 0.3

@patch('mediapipe.solutions.face_detection.FaceDetection')
def test_detector_initialization(mock_mp):
    FaceDetector()
    mock_mp.assert_called_once()

@patch('PIL.Image.open')
@patch('mediapipe.solutions.face_detection.FaceDetection')
def test_detect_no_face(mock_mp, mock_image):
    # Setup mock image
    mock_img_obj = MagicMock()
    mock_img_obj.size = (100, 100)
    mock_img_obj.convert.return_value = mock_img_obj
    mock_image.return_value = mock_img_obj
    
    # Setup mock detector
    mock_detector_instance = mock_mp.return_value
    mock_detector_instance.process.return_value.detections = None
    
    detector = FaceDetector()
    roi, dims = detector.detect(b"fake_bytes")
    
    assert roi is None
    assert dims == (100, 100)
