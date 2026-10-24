"""Room count follows len(ROOMS), including a 5-room product."""
from delivery_copy import all_rooms_unlock_line, master_code_blanks
from image_prompts import build_hero_prompt, build_index_hero_wide_prompt
from build_slides import room_code_box_layout, room_is_last
from build_thumbnails import domain_strip_layout, wide_room_card_boxes, wide_watermark_y


class _Product:
    def __init__(self, rooms):
        self.rooms = rooms
        self.short_title = "Mission"
        self.subtitle = "Mission"
        self.grade = "6th Grade"
        self.subject = "Math"
        self.tagline = "Crack the codes."
        self.theme_icons = "Lock"
        self.images = {}


def _rooms(names):
    return [
        {
            "number": i + 1,
            "preview_name": name,
            "name": name,
            "domain_label": name,
            "blurb": name,
        }
        for i, name in enumerate(names)
    ]


def test_hero_prompts_include_every_room():
    names = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon"]
    product = _Product(_rooms(names))
    hero = build_hero_prompt(product)
    wide = build_index_hero_wide_prompt(product)
    for name in names:
        assert name in hero
        assert name in wide


def test_final_unlock_boxes_match_room_count():
    boxes = room_code_box_layout(5)
    assert len(boxes) == 5
    prev_end = 0.0
    for x, width in boxes:
        assert width > 1.0
        assert x >= prev_end - 1e-9
        assert x + width <= 10.0 + 1e-9
        prev_end = x + width


def test_four_room_code_boxes_still_fit():
    boxes = room_code_box_layout(4)
    assert len(boxes) == 4
    assert boxes[-1][0] + boxes[-1][1] <= 10.0 + 1e-9


def test_room_is_last_follows_list_not_four():
    rooms = [{"number": n} for n in range(1, 6)]
    assert room_is_last({"number": 4}, rooms) is False
    assert room_is_last({"number": 5}, rooms) is True
    assert room_is_last({"number": 4}, rooms[:4]) is True


def test_five_domain_boxes_stay_inside_cover():
    boxes = domain_strip_layout(5, width=1200)
    assert len(boxes) == 5
    prev_end = 0
    for x, width in boxes:
        assert width > 0
        assert x >= prev_end
        assert x + width <= 1200
        prev_end = x + width


def test_four_domain_boxes_keep_width():
    boxes = domain_strip_layout(4, width=1200)
    assert [width for _, width in boxes] == [240, 240, 240, 240]
    assert boxes[-1][0] + boxes[-1][1] <= 1200


def test_five_room_cards_clear_watermark():
    boxes = wide_room_card_boxes(5, right_x=1192)
    assert len(boxes) == 5
    mark = wide_watermark_y(5, boxes)
    for _x, y, _w, h in boxes:
        assert y + h <= mark
    assert mark < 960


def test_four_room_watermark_stays_put():
    boxes = wide_room_card_boxes(4, right_x=1192)
    assert wide_watermark_y(4, boxes) == 520
    _x, y, _w, h = boxes[-1]
    assert y + h <= 520


def test_unlock_line_and_master_blanks_follow_count():
    line = all_rooms_unlock_line(5)
    assert "5 rooms" in line
    assert "FOUR" not in line
    assert master_code_blanks(5).count("_______") == 5
    assert master_code_blanks(4).count("_______") == 4
