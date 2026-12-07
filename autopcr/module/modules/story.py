from ..modulebase import *
from ..config import *
from ...core.pcrclient import pcrclient
from ...core.apiclient import ApiException, NetworkException, apiclient
from ...model.error import *
from ...db.database import db
from ...model.enums import *
from ...util.linq import flow
from ...util.substory import GetSubStoryReader
from typing import Set

@name('阅读公会剧情')
@default(True)
class guild_story_reading(Module):

    async def do_task(self, client: pcrclient):

        def guild_love_sum(guild_id: int) -> int:
            return (
            flow(getattr(db.guild_data[guild_id], f"member{i}") for i in range(1, 31)) 
            .where(lambda x: x != 0 and x in client.data.unit_love_data) 
            .sum(lambda x: client.data.unit_love_data[x].love_level)
            )

        read_story = set(client.data.read_story_ids)
        read_story.add(0) # no pre story
        for story in db.guild_story:
            if (
                story.story_id not in read_story and
                story.pre_story_id in read_story and
                guild_love_sum(story.requirement_id) >= story.love_level
                ):
                await client.read_story(story.story_id)
                read_story.add(story.story_id)
                self._log(f"阅读了{story.title}")

        if not self.log:
            raise SkipError("不存在未阅读的公会剧情")
        client.data.read_story_ids = list(read_story)
        self._log(f"共{len(self.log)}篇")

@name('阅读生日剧情')
@default(True)
class birthday_story_reading(Module):

    async def do_task(self, client: pcrclient):
        read_story = set(client.data.read_story_ids)
        read_story.add(0) # no pre story
        for story in db.birthday_story:
            start_time = db.parse_time(story.start_time)
            now = apiclient.datetime
            if now < start_time:
                continue
            if (
                story.story_id not in read_story and
                story.pre_story_id in read_story
                ):
                await client.read_story(story.story_id)
                read_story.add(story.story_id)
                self._log(f"阅读了{story.title if story.title else story.sub_title}")

        if not self.log:
            raise SkipError("不存在未阅读的生日剧情")
        client.data.read_story_ids = list(read_story)
        self._log(f"共{len(self.log)}篇")

@description('除了法吉他')
@name('阅读角色剧情')
@default(False)
class unit_story_reading(Module):
    async def do_task(self, client: pcrclient):
        read_story = set(client.data.read_story_ids)
        read_story.add(0) # no pre story
        now = apiclient.datetime
        for story in db.unit_story:
            if story.story_group_id == 1255:  # 忽略魔姬剧情
                continue
            if (
                story.read_process_flag and
                story.story_id not in read_story and
                (story.pre_story_id in read_story or now >= db.parse_time(story.force_unlock_time)) and
                (story.pre_story_id_2 in read_story or now >= db.parse_time(story.force_unlock_time_2)) and
                story.story_group_id in client.data.unit_love_data and 
                client.data.unit_love_data[story.story_group_id].love_level >= story.love_level and
                apiclient.datetime >= db.parse_time(story.start_time) and
                apiclient.datetime <= db.parse_time(story.end_time)
                ):
                await client.read_story(story.story_id)
                read_story.add(story.story_id)
                self._log(f"阅读了{story.title}")

        if not self.log:
            raise SkipError("不存在未阅读的角色剧情")
        client.data.read_story_ids = list(read_story)
        self._log(f"共{len(self.log)}篇")

@name('阅读主线剧情')
@default(True)
class main_story_reading(Module):
    async def do_task(self, client: pcrclient):
        read_story = set(client.data.read_story_ids)
        read_story.add(0) # no pre story
        now = apiclient.datetime
        for story in db.main_story:
            start_time = db.parse_time(story.start_time)
            if now < start_time:
                self._log(f"剧情{story.title}解锁时间为{story.start_time}，无法观看\n")
                break
            if story.story_id not in read_story and story.pre_story_id in read_story:
                if not await client.unlock_quest_id(story.unlock_quest_id):
                    self._log(f"区域{story.unlock_quest_id}未通关，无法观看{story.title}\n")
                    break
                await client.read_story(story.story_id)
                read_story.add(story.story_id)
                self._log(f"阅读了{story.title}")

        client.data.read_story_ids = list(read_story)
        if not self.log:
            raise SkipError("不存在未阅读的主线剧情")
        self._log(f"共{len(self.log)}篇")

@name('阅读露娜塔剧情')
@default(True)
class tower_story_reading(Module):
    async def _check_ex_quest_progress(self, client: pcrclient, quest_id: int) -> bool:
        try:
            top = await client.get_tower_top(return_cleared_ex_quest=True)
        except ApiException as error:
            self._log(f"tower/top 查询失败，status={error.status}，result_code={error.result_code}，{error}")
            return False
        except (NetworkException, SkipError) as error:
            self._log(f"tower/top 查询未完成（{type(error).__name__}）")
            return False

        cleared = top.cleared_ex_quest_ids
        is_cleared = cleared is not None and quest_id in cleared
        if cleared is None:
            progress = "未返回 cleared_ex_quest_ids"
        else:
            progress = (f"cleared_ex_quest_ids 包含 {quest_id}={is_cleared}，"
                        f"共 {len(cleared)} 项，最大的 5 个 ID={sorted(cleared)[-5:]}")
        self._log(f"tower/top 返回 next_quest_id={top.next_quest_id}，{progress}")
        return is_cleared

    async def do_task(self, client: pcrclient):
        read_story = set(client.data.read_story_ids)
        read_story.add(0) # no pre story
        read_count = 0
        now = apiclient.datetime
        for story in db.tower_story:
            if (story.story_id in read_story or story.pre_story_id not in read_story
                    or now < db.parse_time(story.start_time)):
                continue

            quest_id = story.unlock_quest_id
            story_info = (f"《{story.title}》story_id={story.story_id}，"
                          f"pre_story_id={story.pre_story_id}，unlock_quest_id={quest_id}")
            if not await client.unlock_quest_id(quest_id):
                quest = db.tower_quest.get(quest_id)
                ex_floor = None
                if quest is not None:
                    required_floor = str(quest.floor_num)
                else:
                    ex_floor = next((q.floor_num for q in db.tower_quest.values()
                                     if q.open_tower_ex_quest_id == quest_id), None)
                    required_floor = f"{ex_floor} 层 EX" if ex_floor is not None else "未找到对应塔层"
                tower = client.data.tower_status
                cleared_floor = tower.cleared_floor_num if tower is not None else None
                cleared_ex = tower.max_cleared_ex_quest_id if tower is not None else None
                # EX 分别记录通关。登录只返回最高已通关 ID，其他 EX 需查通关名单。
                ex_cleared = ex_floor is not None and (
                    cleared_ex == quest_id or await self._check_ex_quest_progress(client, quest_id)
                )
                if not ex_cleared:
                    self._log(f"{story_info}，未确认所需关卡已通关，未请求剧情接口。"
                              f"要求楼层={required_floor}，登录 cleared_floor_num={cleared_floor}，"
                              f"max_cleared_ex_quest_id={cleared_ex}")
                    break

            try:
                await client.read_story(story.story_id)
            except ApiException as error:
                self._log(f"{story_info}，剧情接口返回错误，"
                          f"status={error.status}，result_code={error.result_code}")
                raise
            read_story.add(story.story_id)
            read_count += 1
            self._log(f"阅读了{story.title}")

        client.data.read_story_ids = list(read_story)
        if not self.log:
            raise SkipError("不存在未阅读的露娜塔剧情")
        self._log(f"共{read_count}篇")

@name('阅读活动剧情')
@default(True)
class hatsune_story_reading(Module):
    def update_unlock_story(self, unlock_story: Set[int], resp):
        if resp.unlock_story_ids:
            unlock_story.update(resp.unlock_story_ids)

    async def do_task(self, client: pcrclient):
        read_story = set(client.data.read_story_ids or [])
        read_story.add(0) # no pre story
        unlock_story = set(client.data.unlock_story_ids or [])
        open_hatsune_id = set(hatsune.event_id for hatsune in db.get_open_hatsune())
        for story in db.event_story_detail:
            if story.story_id not in read_story and story.story_id in unlock_story:
                if (story.visible_type == eStoryVisibleType.EVENT_SPECIAL_STORY or 
                    story.visible_type == eStoryVisibleType.EVENT_SPECIAL_EPISODE or 
                    story.visible_type == eStoryVisibleType.HIDDEN_BY_READ_CONDITION or 
                    story.visible_type == eStoryVisibleType.PRE_RELEASE_STORY or 
                    story.visible_type == eStoryVisibleType.PRE_STORYID_AND_LOVE_LEVEL) and \
                        story.pre_story_id in read_story:
                    resp = await client.read_story(story.story_id)
                    read_story.add(story.story_id)
                    self.update_unlock_story(unlock_story, resp)
                    self._log(f"阅读了{story.title}")

                elif story.visible_type == eStoryVisibleType.SEASONALY_DUMMY_STORY: 
                    event_id = db.event_story_data[story.story_group_id].value
                    if event_id not in open_hatsune_id:
                        continue
                    event_top = await client.get_hatsune_top(event_id)
                    additional_stories = {story.story_id: story for story in event_top.additional_stories} if event_top.additional_stories else {}
                    if story.story_id in additional_stories and \
                            additional_stories[story.story_id].is_unlocked and \
                            not additional_stories[story.story_id].is_readed:
                        resp = await client.read_story(story.story_id)
                        read_story.add(story.story_id)
                        self.update_unlock_story(unlock_story, resp)
                        self._log(f"阅读了{story.title}")
                # Refraction TODO

        seven_story_list = client.data.seven_story_list if client.data.seven_story_list is not None else {}
        for event in db.get_active_seven():
            event_storys = seven_story_list.get(event.event_id, {})
            for story_info in event_storys.values():
                if story_info.status == eEventSubStoryStatus.READED:
                    read_story.add(story_info.story_id)
            for story in db.seven_event_story_data.get(event.event_id, []):
                story_info = event_storys.get(story.story_id)
                if not story_info:
                    continue
                if story_info.status != eEventSubStoryStatus.UNREAD:
                    continue

                resp = await client.read_story(story.story_id)
                read_story.add(story.story_id)
                self.update_unlock_story(unlock_story, resp)
                story_info.status = eEventSubStoryStatus.READED
                title = f"{story.title}-{story.sub_title}" if story.sub_title else story.title
                self._log(f"阅读了{title}")

        mre_story_list = client.data.mre_story_list if client.data.mre_story_list is not None else {}
        for schedule in db.get_active_mre_schedules():
            top = await client.mre_top(schedule.schedule_id)
            while True:
                story_infos = mre_story_list.get(schedule.mre_id, {})
                unlocked_story_ids = set(top.unlock_story_id_list or [])
                unlocked_story_ids.update(
                    story_id for story_id, info in story_infos.items()
                    if info.status == eEventSubStoryStatus.UNREAD
                )
                stories = sorted(
                    (
                        db.mre_story_data[story_id]
                        for story_id in unlocked_story_ids
                        if story_id in db.mre_story_data
                        and db.mre_story_data[story_id].mre_id == schedule.mre_id
                    ),
                    key=lambda story: story.story_index,
                )
                story = next(
                    (
                        story for story in stories
                        if story.story_id not in read_story
                        and (
                            story.story_id not in story_infos
                            or story_infos[story.story_id].status == eEventSubStoryStatus.UNREAD
                        )
                    ),
                    None,
                )
                if not story:
                    break

                resp = await client.read_story(story.story_id)
                read_story.add(story.story_id)
                self.update_unlock_story(unlock_story, resp)
                mre_story_list = client.data.mre_story_list or mre_story_list
                title = f"{story.title}-{story.sub_title}" if story.sub_title else story.title
                self._log(f"阅读了{title}")

        if not self.log:
            raise SkipError("不存在未阅读的活动剧情")
        client.data.read_story_ids = list(read_story)
        client.data.unlock_story_ids = list(unlock_story)
        client.data.seven_story_list = seven_story_list
        client.data.mre_story_list = mre_story_list
        self._log(f"共{len(self.log)}篇")

@description('阅读新活动的额外剧情')
@name('阅读新活动子剧情')
@default(True)
class seven_obtent_reading(Module):
    def get_story_title(self, story_id: int) -> str:
        story = db.seven_story_detail[story_id]
        return f"{story.title}-{story.sub_title}" if story.sub_title else story.title

    async def do_task(self, client: pcrclient):
        read_story = set(client.data.read_story_ids or [])
        read_story.add(0)
        seven_story_list = client.data.seven_story_list if client.data.seven_story_list is not None else {}

        for event in db.get_active_seven():
            if not db.seven_obtent_story_data.get(event.event_id):
                continue
            top = await client.get_seven_top(event.event_id)
            killed_boss = [info.quest_id for info in top.boss_info or [] if info.appear_num > 1]

            condition = db.seven_contents_condition.get((event.event_id, 4))
            if condition and \
                (not condition.condition_story or condition.condition_story not in read_story) and \
                (not condition.condition_boss or condition.condition_boss not in killed_boss):
                self._log(f"{db.event_name.get(event.event_id, event.event_id)}未解锁活动子剧情")
                continue

            while True:
                await client.get_seven_obtent_top(event.event_id)
                event_storys = seven_story_list.get(event.event_id, {})
                unread_story = None
                for story in db.seven_obtent_story_data.get(event.event_id, []):
                    story_info = event_storys.get(story.story_id)
                    if not story_info:
                        continue
                    if story_info.status == eEventSubStoryStatus.READED:
                        read_story.add(story.story_id)
                        continue
                    if story_info.status != eEventSubStoryStatus.UNREAD:
                        continue
                    unread_story = story
                    break

                if not unread_story:
                    break

                await client.read_story(unread_story.story_id)
                read_story.add(unread_story.story_id)
                event_storys[unread_story.story_id].status = eEventSubStoryStatus.READED
                self._log(f"阅读了{self.get_story_title(unread_story.story_id)}")

        if not self.log:
            raise SkipError("不存在未阅读的新活动子剧情")
        client.data.read_story_ids = list(read_story)
        client.data.seven_story_list = seven_story_list
        self._log(f"共{len(self.log)}篇")

@name('阅读活动子剧情')
@default(True)
class hatsune_sub_story_reading(Module):
    async def do_task(self, client: pcrclient):
        for sub_storys in client.data.event_sub_story.values() or []:
            reader = GetSubStoryReader(sub_storys, client)
            if not reader:
                self._warn(f"暂不支持的活动{db.event_name[sub_storys.event_id]}")
                continue

            if reader.special:
                await reader.special_read(sub_storys, self._log)
                continue

            await reader.prepare()

            if any(sub_story.status == eEventSubStoryStatus.ADDED for sub_story in sub_storys.sub_story_info_list):
                await reader.confirm()
            for sub_story in await reader.sort_by_time(sub_storys.sub_story_info_list):
                if sub_story.status == eEventSubStoryStatus.UNREAD and reader.is_readable(sub_story.sub_story_id):
                    await reader.read(sub_story.sub_story_id)
                    self._log(f"阅读了{reader.title(sub_story.sub_story_id)}")
                    sub_story.status = eEventSubStoryStatus.READED
                if sub_story.status == eEventSubStoryStatus.READED and reader.is_puzzle_piece(sub_story.sub_story_id):
                    await reader.place_piece(sub_story.sub_story_id)
                    self._log(f"放置了{reader.title(sub_story.sub_story_id)}碎片")
                    sub_story.status = eEventSubStoryStatus.PUZZLE_PLACED
        if not self.log:
            raise SkipError("不存在未阅读的活动子剧情")
        else:
            self._log(f"共{len(self.log)}篇")

@description('阅读当期活动和已通关外传')
@name('阅读活动信赖度')
@default(True)
class hatsune_dear_reading(Module):

    def get_dear_title(self, event_id: int, story_id: int) -> str:
        try:
            group_id = db.dear_story_data[event_id].story_group_id
            dear_story = db.dear_story_detail[group_id][story_id]
            return f"{dear_story.title}-{dear_story.sub_title}"
        except Exception as e:
            import traceback
            traceback.print_exc()
            return f"未知剧情{event_id}-{story_id}"

    async def do_task(self, client: pcrclient):
        shiori_event = await client.get_shiori_top()
        for event_id in shiori_event.clear_event_list:
            if self.find_cache(str(event_id)):
                continue
            if event_id not in db.dear_story_data:
                continue

            resp = await client.get_shiori_event_top(event_id)
            if not resp.unchoiced_dear_story_id_list and \
               all(story_id not in client.data.unlock_story_ids for story_id in db.dear_story_detail[db.dear_story_data[event_id].story_group_id]):
                event_name = db.event_name[event_id]
                self._log(f"活动{event_name}信赖度未解锁")
                continue

            resp = await client.get_shiori_dear_top(event_id)
            for story in resp.unlock_dear_story_info_list:
                if not story.is_choiced:
                    await client.read_shiori_dear(event_id, story.story_id)
                    title = self.get_dear_title(event_id, story.story_id)
                    self._log(f"阅读了{title}")

            resp = await client.get_shiori_dear_top(event_id)
            group_id = db.dear_story_data[event_id].story_group_id
            if sum(1 for story in resp.unlock_dear_story_info_list if story.is_choiced) == len(db.dear_story_detail[group_id]):
                self.save_cache(str(event_id), 'readed')

        for event in db.get_open_hatsune():
            resp = (await client.get_hatsune_top(event.event_id))
            if not resp.unchoiced_dear_story_id_list:
                continue
            resp = (await client.get_hatsune_dear_top(event.event_id))
            for story in resp.unlock_dear_story_info_list:
                if not story.is_choiced:
                    await client.read_hatsune_dear(event.event_id, story.story_id)
                    title = self.get_dear_title(event.event_id, story.story_id)
                    self._log(f"阅读了{title}")

        if not self.log:
            raise SkipError("不存在未阅读的活动信赖度剧情")
        self._log(f"共{len(self.log)}篇")

@name('阅读究极炼成剧情')
@default(True)
@description('获得每日炼成资源')
class alces_story_reading(Module):
    async def do_task(self, client: pcrclient):
        top = await client.alces_top()
        if client.data.alces_appear_story_flag == 0:
            raise SkipError("今日究极炼成剧情已阅读")
        rewards = []
        if not client.data.alces_receive_tutorial_item_flag:
            if len(client.data.ex_equips) >= client.data.settings.ex_equip.ex_equip_limit_possession_num:
                raise AbortError("EX装备已满，无法领取剧情彩装")
            resp = await client.alces_receive_tutorial_item()
            rewards.extend(resp.reward_list)
        resp = await client.alces_read_story(top.appear_story_id)
        rewards.extend(resp.reward_list)

        self._log(f"阅读了{db.alces_story[top.appear_story_id].title}，获得了：")
        self._log(await client.serialize_reward_summary(rewards))
