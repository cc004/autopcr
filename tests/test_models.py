import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock, patch

from autopcr.core.pcrclient import pcrclient
from autopcr.db.models import Base
from autopcr.model import common, requests, responses
from autopcr.model.enums import eMissionProgressScheme
from autopcr.model.error import AbortError
from autopcr.model.modelbase import Request, Response
from autopcr.module.modules.gacha import monthly_gacha


class ModelTests(unittest.TestCase):
    def test_request_routes_and_response_types(self):
        routes = set()
        for name, cls in vars(requests).items():
            if not isinstance(cls, type) or cls.__module__ != requests.__name__:
                continue
            if not issubclass(cls, Request):
                continue
            with self.subTest(request=name):
                request = cls()
                self.assertTrue(request.url)
                self.assertNotIn(request.url, routes)
                routes.add(request.url)
                expected = getattr(responses, name.removesuffix("Request") + "Response")
                self.assertIs(request.response_type, expected)
        self.assertIn("equipment/specialize_unique_1", routes)
        self.assertIn("event/hatsune/quest_skip_multiple", routes)

    def test_nested_response(self):
        response = Response[responses.HomeIndexResponse].model_validate({
            "data": {
                "notification": {"mission_progress": [{"mission_scheme_id": 4}]},
                "battlepass_info_list": [{"line_received_level_list": [{"level": 7}]}],
            },
        })
        self.assertEqual(response.data.battlepass_info_list[0].line_received_level_list[0].level, 7)
        progress = response.data.notification.mission_progress[0]
        self.assertIs(progress.mission_scheme_id, eMissionProgressScheme.BATTLEPASS)

    def test_compatible_payloads(self):
        self.assertEqual(common.ExtraEquipSlot(slot=2).slot, 2)
        self.assertEqual(common.CaravanCoinShopData(season_id=3).season_id, 3)
        profile = common.ProfileQuestInfo(talent_quest=[{"talent_id": 5, "clear_count": 8}])
        self.assertEqual(profile.talent_quest[0].clear_count, 8)
        self.assertEqual(common.DungeonUnit(skill_limit_counter=1).skill_limit_counter, 1)
        unit = common.DungeonUnit(skill_limit_counter=[{"counter": 3}])
        self.assertEqual(unit.skill_limit_counter[0].counter, 3)
        event = {"event_id": 42}
        self.assertEqual(responses.HatsuneTopResponse(event_status=event).event_status.event_id, 42)
        self.assertEqual(responses.HatsuneTopResponse(event_status=[event]).event_status[0].event_id, 42)

    def test_master_schema(self):
        tables = Base.metadata.tables
        self.assertIn("main_skill_revolution_1", tables["unit_skill_data"].c)
        self.assertIn("wave_group_id", tables["invasion_quest_data"].c)
        self.assertEqual(tables["unit_rarity"].primary_key.columns.keys(), ["unit_id", "rarity"])
        unique = [i.columns.keys() for i in tables["item_source_system_data"].indexes if i.unique]
        self.assertIn(["item_id", "system_id"], unique)


class ProtocolAdapterTests(unittest.IsolatedAsyncioTestCase):
    async def test_room_and_shop_requests(self):
        client = pcrclient.__new__(pcrclient)
        client.request = AsyncMock(side_effect=lambda request: request)
        client.data = SimpleNamespace(get_shop_gold=lambda shop_id: 1000)
        item = common.RoomUserItem(serial_id=5, room_item_level=2)
        room = await client.room_level_up_item(item)
        self.assertEqual(room.url, "room/multi_level_up")
        self.assertEqual(room.model_dump(exclude_none=True), {
            "level_up_list": [{"serial_id": 5, "after_level": 3}],
        })
        shop = await client.shop_buy_item(201, [5, 6])
        self.assertEqual(shop.url, "shop/buy_bulk")
        self.assertEqual([(i.slot_id, i.count) for i in shop.buy_item_list], [(5, 1), (6, 1)])

    async def test_dungeon_reset_uses_requested_area(self):
        manager = SimpleNamespace(dungeon_area_id=31001, dungeon_avaliable=False)
        response = responses.DungeonResetResponse(rest_challenge_count=[
            {"dungeon_type": 2, "count": 0}, {"dungeon_type": 1, "count": 1},
        ])
        with patch("autopcr.model.handlers.db") as db:
            db.dungeon_area = {31001: SimpleNamespace(dungeon_type=1)}
            await response.update(manager, requests.DungeonResetRequest(dungeon_area_id=31001))
        self.assertEqual(manager.dungeon_area_id, 0)
        self.assertTrue(manager.dungeon_avaliable)

    async def test_ambiguous_monthly_pool_stops_before_draw(self):
        resident = common.MonthlyGachaInfo(end_time=4102444800, original_gacha_id=7)
        index = responses.GachaIndexResponse(gacha_info=[{"id": 7}, {"id": 8, "original_gacha_id": 7}])
        client = SimpleNamespace(
            data=SimpleNamespace(resident_info=resident),
            get_gacha_index=AsyncMock(return_value=index),
            exec_gacha_aware=AsyncMock(),
        )
        with self.assertRaisesRegex(AbortError, "无法唯一确定"):
            await monthly_gacha.do_task(Mock(), client)
        client.exec_gacha_aware.assert_not_awaited()
