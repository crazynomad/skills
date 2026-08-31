import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))

from atlas_video import generate_video  # noqa: E402


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


class AtlasVideoTest(unittest.TestCase):
    def test_submit_once_then_poll_to_completion(self):
        responses = [
            FakeResponse({"code": 200, "data": {"id": "prediction-test"}}),
            FakeResponse({"code": 200, "data": {"status": "processing"}}),
            FakeResponse(
                {
                    "code": 200,
                    "data": {
                        "status": "completed",
                        "outputs": ["https://example.test/video.mp4"],
                    },
                }
            ),
        ]

        with patch("atlas_video.urllib.request.urlopen", side_effect=responses) as urlopen:
            output = generate_video(
                api_key="test-key",
                prompt="paper boat on a puddle",
                model="bytedance/seedance-2.0-mini/text-to-video",
                duration=4,
                resolution="480p",
                ratio="16:9",
                generate_audio=False,
                api_base="https://example.test/api/v1",
                poll_interval=0,
                timeout=2,
            )

        self.assertEqual(output, "https://example.test/video.mp4")
        requests = [call.args[0] for call in urlopen.call_args_list]
        self.assertEqual(sum(request.get_method() == "POST" for request in requests), 1)
        self.assertEqual(json.loads(requests[0].data)["duration"], 4)


if __name__ == "__main__":
    unittest.main()
