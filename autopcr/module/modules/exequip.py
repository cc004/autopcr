from ...util.linq import flow
from ...util.ilp_solver import ex_equip_power_max_cost_flow
from ...model.common import ExtraEquipChangeSlot, ExtraEquipChangeUnit, InventoryInfoPost, AlcesSubStatusResult, ExtraEquipSubStatus
from ..modulebase import *
from ..config import *
from ...core.pcrclient import pcrclient
from ...model.error import *
from ...db.database import db
from ...model.enums import *
from collections import Counter
from ...model.custom import UnitAttribute

ALCES_AUTO_EXEC_COUNT = 100


def _normal_ex_equip_state(client: pcrclient):
    return {
        str(unit_id): {str(ex_slot.slot): ex_slot.serial_id for ex_slot in unit.ex_equip_slot}
        for unit_id, unit in client.data.unit.items()
    }

def _group_ex_equip_changes(changes):
    grouped = {}
    for unit_id, slot, serial_id in changes:
        grouped.setdefault(unit_id, []).append(ExtraEquipChangeSlot(slot=slot, serial_id=serial_id))
    return [ExtraEquipChangeUnit(unit_id=unit_id, ex_equip_slot=slots, cb_ex_equip_slot=None) for unit_id, slots in grouped.items()]

def _ex_equip_state_cache_path(module: Module):
    from os.path import join
    return join(CACHE_DIR, "modules", "ex_equip_state", module._parent.id + ".json")

def _save_ex_equip_state_cache(module: Module, state):
    from os import makedirs
    from os.path import dirname
    import json
    cache_path = _ex_equip_state_cache_path(module)
    makedirs(dirname(cache_path), exist_ok=True)
    with open(cache_path, "w") as f:
        json.dump(state, f)

def _load_ex_equip_state_cache(module: Module):
    from os.path import exists
    import json
    cache_path = _ex_equip_state_cache_path(module)
    if not exists(cache_path):
        return None
    with open(cache_path, "r") as f:
        return json.load(f)


@name('彩装究极炼成')
@default(True)
@booltype('ex_equip_rainbow_enhance_stepwise', '逐次强化', True)
@inttype('ex_equip_rainbow_enhance_pt_hold', '保留pt数(w)', 10, list(range(0, 10000)))
@ExEquipSubStatusRankConfig('ex_equip_rainbow_enhance_rank', '属性优先级')
@inttype('ex_equip_rainbow_enhance_no_max_num', '非满属性个数', 1, [0, 1, 2, 3, 4])
@ExEquipSubStatusConfig('ex_equip_rainbow_enchance_sub_status_4', '炼成属性4')
@ExEquipSubStatusConfig('ex_equip_rainbow_enchance_sub_status_3', '炼成属性3')
@ExEquipSubStatusConfig('ex_equip_rainbow_enchance_sub_status_2', '炼成属性2')
@ExEquipSubStatusConfig('ex_equip_rainbow_enchance_sub_status_1', '炼成属性1')
@texttype('ex_equip_rainbow_enchance_id', '彩装id', 0)
@singlechoice('ex_equip_rainbow_enchance_action', '做什么', '看属性', ['看属性', '炼成', '看概率'])
@description('看属性指获取彩装id和炼成属性,炼成则进行究极炼成,看概率指根据炼成记录统计各属性概率,非满属性指属性值不必最大,以便手动用光球强化.属性优先级指目标属性值一样时,比较其他属性决定保留或放弃,优先级是按顺序从高到低,目标属性的优先级最高,不受属性优先级影响.满强目标属性会自动锁住.炼成属性只提供攻击/贯通/暴击等统一选项,后端会按装备自身支持的物理或魔法系列自动解析(物攻或魔攻/物贯或法贯/物爆或法爆),无需在物魔之间切换.逐次强化每次只炼成一次，速度较慢。达标目标数量增加时接受，减少时放弃，数量相同时仅接受加权分数更高的结果。')
class ex_equip_rainbow_enchance(Module):

    async def do_task(self, client: pcrclient):
        ex_equip_rainbow_enchance_action = self.get_config('ex_equip_rainbow_enchance_action')
        if ex_equip_rainbow_enchance_action == '看属性':
            items = flow(client.data.ex_equips.values()) \
                .where(lambda ex: db.get_ex_equip_rarity(ex.ex_equipment_id) == 5) \
                .to_list()
            # 装备 ID 编码了类型和元素/名称，直接按 ID 排序即可同时实现分组+元素排序，无需查表
            items.sort(key=lambda ex: ex.ex_equipment_id)
            msg = flow(items) \
                .select(lambda ex: f"{ex.serial_id}: {db.get_ex_equip_name(ex.ex_equipment_id)} "
                                  f"{db.get_ex_equip_sub_status_str(ex.ex_equipment_id, ex.sub_status or [])}") \
                .to_list()
            cnt = len(msg)
            if not cnt:
                raise SkipError("无彩装")
            msg = '\n'.join(msg)
            self._log(f"{cnt}件彩装:\n{msg}")
        elif ex_equip_rainbow_enchance_action == '看概率':
            for equip, data in self.iter_cache():
                total = sum(data.values())
                if total == 0:
                    continue
                equip = int(equip)
                self._log(f"{db.get_ex_equip_name(equip)}({total}次词条刷新)")
                info = flow(data.items()) \
                    .where(lambda kv: kv[0] != 'total') \
                    .select(lambda kv: (list(map(int, kv[0].split('-'))), kv[1])) \
                    .group_by(lambda kv: kv[0][0]) \
                    .to_dict(lambda g: g.key, lambda g: g.to_list())
                for status in sorted(info):
                    status_info = info[status]
                    status_info.sort(key=lambda x: x[0][1])
                    msg = '/'.join([f"{db.get_ex_equip_sub_status_str(equip, [ExtraEquipSubStatus(status=k, step=s)])}: {v/total * 100:.2f}%" for (k, s), v in status_info])
                    self._log(f"  {msg}")
                self._log("")

        elif ex_equip_rainbow_enchance_action == '炼成':
            serial_id = self.get_config('ex_equip_rainbow_enchance_id')
            if not serial_id.isdigit():
                raise AbortError("彩装id非法")
            serial_id = int(serial_id)
            if serial_id not in client.data.ex_equips or db.get_ex_equip_rarity(client.data.ex_equips[serial_id].ex_equipment_id) != 5:
                raise AbortError("彩装id不存在")
            
            ex_equip_id = client.data.ex_equips[serial_id].ex_equipment_id
            group = db.ex_equipment_sub_status_group[ex_equip_id]
            sub_status_data = db.ex_equipment_sub_status[group.group_id]
            target_sub_status = Counter()
            for i in range(1, 5):
                val = self.get_config(f'ex_equip_rainbow_enchance_sub_status_{i}')
                if val:
                    try:
                        target_sub_status[db.resolve_ex_equip_sub_status(ex_equip_id, val)] += 1
                    except ValueError as e:
                        raise AbortError(f"该装备不支持的炼成属性: {e}")

            invalid_status = [status for status in target_sub_status if status not in sub_status_data]
            if invalid_status:
                raise AbortError(f"炼成属性包含该装备不支持的属性: {', '.join(UnitAttribute.index2ch[eParamType(s)] for s in invalid_status)}")

            self.cache_info = self.find_cache(str(ex_equip_id))
            if not self.cache_info:
                self.cache_info = Counter()
            else:
                self.cache_info = Counter(self.cache_info)

            base = 1
            self.weight = Counter()
            rank_order = []
            for key in self.get_config('ex_equip_rainbow_enhance_rank'):
                try:
                    resolved = db.resolve_ex_equip_sub_status(ex_equip_id, key)
                except ValueError:
                    continue
                if resolved not in rank_order:
                    rank_order.append(resolved)
            for key in rank_order[::-1]:
                if key not in target_sub_status:
                    self.weight[key] += base
                    base *= 30
            for key in target_sub_status:
                self.weight[key] += base

            # self._log(f"各属性加权值: " + ', '.join(f"{UnitAttribute.index2ch[eParamType(k)]}: {v}" for k, v in self.weight.items()))

            no_max_num = self.get_config('ex_equip_rainbow_enhance_no_max_num')
            stepwise = self.get_config('ex_equip_rainbow_enhance_stepwise')
            target_cnt = sum(target_sub_status.values())

            if no_max_num > target_cnt:
                raise AbortError(f"非满属性个数{no_max_num}不能大于非任意的目标属性个数{target_cnt}")

            top = await client.alces_top()
            if top.pending_alces_data:
                if top.pending_alces_data.serial_id != serial_id:
                    raise AbortError(f"{top.pending_alces_data.serial_id}炼成属性待决定,请先自行决定")
                _, pending_target_step = self.get_alces_auto_target(
                    client, serial_id, target_sub_status, no_max_num
                )
                await self.decide_alces(
                    client,
                    top.pending_alces_data,
                    target_sub_status,
                    target_step=pending_target_step,
                )

            consume_cnt = Counter()
            alces_exec_cnt = 0
            last_lock_cnt = 0
            stop = False

            self._log(f"当前彩装属性 " +
                      f"{serial_id}: {db.get_ex_equip_name(client.data.ex_equips[serial_id].ex_equipment_id)} "
                      f"{db.get_ex_equip_sub_status_str(client.data.ex_equips[serial_id].ex_equipment_id, client.data.ex_equips[serial_id].sub_status or [])}")

            pt_hold = self.get_config('ex_equip_rainbow_enhance_pt_hold')
                
            while not stop:
                achived_max_cnt, achived_cnt = await self.get_achived_sub_status_cnt(client, serial_id, target_sub_status)
                if achived_max_cnt >= target_cnt - no_max_num and achived_cnt >= target_cnt:
                    self._log("彩装炼成属性已达成目标")
                    break

                lock_cnt = await self.do_lock(client, serial_id, target_sub_status)

                if last_lock_cnt != lock_cnt:
                    self._log(f"L 锁定属性个数{last_lock_cnt} -> {lock_cnt}")
                    last_lock_cnt = lock_cnt

                if client.data.get_inventory(db.ex_rainbow_enhance_pt) <= pt_hold * 10000:
                    self._warn(f"彩装究极炼成PT{client.data.get_inventory(db.ex_rainbow_enhance_pt)}<={pt_hold * 10000}，停止炼成")
                    break

                per_exec_consume = Counter()
                exec_count = 1 if stepwise else ALCES_AUTO_EXEC_COUNT
                for consume, item in db.alces_cost.items():
                    cost = item.count
                    cur = client.data.get_inventory(consume)
                    cost *= lock_cnt + 1
                    per_exec_consume[consume] = cost
                    if cur < cost:
                        self._warn(f"E {db.get_inventory_name_san(consume)}数量{cur}<{cost}，无法进行究极炼成")
                        stop = True
                        continue

                    affordable_count = cur // cost
                    if consume == db.ex_rainbow_enhance_pt:
                        reserve = pt_hold * 10000
                        # 与原单次逻辑一致：只要开始执行时高于保留值，至少允许本轮执行一次。
                        affordable_count = max(1, (cur - reserve) // cost)
                    exec_count = min(exec_count, affordable_count)
                
                if stop:
                    break

                auto_target_status, auto_target_step = self.get_alces_auto_target(
                    client, serial_id, target_sub_status, no_max_num
                )
                resp = await client.alces_exec_auto(
                    serial_id,
                    exec_count,
                    auto_target_status,
                    auto_target_step,
                )
                result_list = resp.sub_status_result_list or []
                if not result_list:
                    raise AbortError("批量究极炼成未返回属性结果")

                for result_index, alces_data in enumerate(result_list, start=1):
                    self.record_alces_result(alces_data)
                    if result_index < len(result_list):
                        self._log(f"批量炼成的第{result_index}次炼成属性: {db.get_ex_equip_sub_status_str(client.data.ex_equips[serial_id].ex_equipment_id, alces_data.sub_status or [])}")

                pending_alces_data = result_list[-1]
                accept = await self.decide_alces(
                    client,
                    pending_alces_data,
                    target_sub_status,
                    record_result=False,
                    target_step=auto_target_step,
                )
                actual_exec_count = len(result_list)
                alces_exec_cnt += actual_exec_count
                for consume, cost in per_exec_consume.items():
                    consume_cnt[consume] += cost * actual_exec_count

                self._log(f"{'A 接受' if accept else 'R 放弃'}批量炼成的第{len(result_list)}次炼成属性: {db.get_ex_equip_sub_status_str(client.data.ex_equips[serial_id].ex_equipment_id, pending_alces_data.sub_status or [])}")

            if alces_exec_cnt:
                self._log(f"共进行了{alces_exec_cnt}次究极炼成，消耗了：")
                for consume in consume_cnt:
                    self._log(f"  {db.get_inventory_name_san(consume)} x {consume_cnt[consume]}")
            self.save_cache(str(client.data.ex_equips[serial_id].ex_equipment_id), self.cache_info)
            self._log(f"最终彩装属性 " +
                      f"{serial_id}: {db.get_ex_equip_name(client.data.ex_equips[serial_id].ex_equipment_id)} "
                      f"{db.get_ex_equip_sub_status_str(client.data.ex_equips[serial_id].ex_equipment_id, client.data.ex_equips[serial_id].sub_status or [])}")
        else:
            raise AbortError(f"未知操作{ex_equip_rainbow_enchance_action}")
    
    async def do_lock(self, client: pcrclient, serial_id: int, target_sub_status: Counter):
        current_max_sub_status = Counter()
        lock_cnt = 0
        for status in client.data.ex_equips[serial_id].sub_status or []:
            to_lock = False
            if current_max_sub_status[status.status] < target_sub_status[status.status] and status.step == 5:
                current_max_sub_status[status.status] += 1
                to_lock = True
                lock_cnt += 1
            if to_lock != status.is_lock:
                await client.alces_lock_slot(serial_id, status.slot_number, to_lock)
        return lock_cnt

    def get_alces_auto_target(self, client: pcrclient, serial_id: int, target_sub_status: Counter, no_max_num: int) -> Tuple[List[int], int]:
        current_sub_status = Counter(
            status.status
            for status in client.data.ex_equips[serial_id].sub_status or []
        )
        current_max_sub_status = Counter(
            status.status
            for status in client.data.ex_equips[serial_id].sub_status or []
            if status.step == 5
        )

        required_max_cnt = sum(target_sub_status.values()) - no_max_num
        achieved_max_cnt = sum((current_max_sub_status & target_sub_status).values())
        if achieved_max_cnt < required_max_cnt:
            current_target_sub_status = current_max_sub_status
            target_step = 5
        else:
            current_target_sub_status = current_sub_status
            target_step = 1

        target_status = [
            status
            for status, count in target_sub_status.items()
            if current_target_sub_status[status] < count
        ]
        return target_status, target_step

    def record_alces_result(self, alces_data: AlcesSubStatusResult):
        for status in alces_data.sub_status:
            if not status.is_lock:
                self.cache_info[f"{status.status}-{status.step}"] += 1

    def get_target_progress(self, sub_status, target_sub_status: Counter, target_step: int) -> int:
        # 已锁定的目标槽始终计数，其余按本次结果中达到 target_step 的目标槽计数
        cnt = Counter()
        for status in sub_status or []:
            if status.is_lock or status.step >= target_step:
                cnt[status.status] += 1
        return sum((cnt & target_sub_status).values())

    async def decide_alces(self, client: pcrclient, alces_data: AlcesSubStatusResult, target_sub_status: Counter, record_result: bool = True, target_step: int = 5):
        if record_result:
            self.record_alces_result(alces_data)

        current_sub_status = client.data.ex_equips[alces_data.serial_id].sub_status or []
        current_progress = self.get_target_progress(current_sub_status, target_sub_status, target_step)
        nxt_progress = self.get_target_progress(alces_data.sub_status, target_sub_status, target_step)

        # 目标词条数量严格变多才无条件接受；数量不变时要求加权分数严格变好。
        accept = nxt_progress > current_progress
        if not accept and nxt_progress == current_progress:
            current_score = sum(status.step * self.weight[status.status] for status in current_sub_status)
            nxt_score = sum(status.step * self.weight[status.status] for status in (alces_data.sub_status or []))
            accept = nxt_score > current_score

        if accept:
            await client.alces_fix_result(alces_data.serial_id)
        else:
            await client.alces_cancel_result(alces_data.serial_id)
        return accept

    async def get_achived_sub_status_cnt(self, client: pcrclient, serial_id: int, target_sub_status: Counter) -> Tuple[int, int]:
        ex_equip = client.data.ex_equips[serial_id]
        current_sub_status = Counter(status.status for status in ex_equip.sub_status or [])
        max_sub_status = Counter(status.status for status in ex_equip.sub_status or [] if status.step == 5)

        achived_cnt = current_sub_status & target_sub_status
        achived_cnt = sum(achived_cnt.values())
        achived_max_cnt = max_sub_status & target_sub_status
        achived_max_cnt = sum(achived_max_cnt.values())
        return achived_max_cnt, achived_cnt

@name('强化EX装')
@default(True)
@booltype('ex_equip_enhance_view', '看消耗', True)
@inttype('ex_equip_enhance_max_num', '满强化个数', 5, list(range(-1, 51)))
@MultiChoiceConfig('ex_equip_enhance_up_kind', '强化种类', [], ['粉', '会战金', '普通金', '会战银'])
@description('仅使用强化PT强化至当前突破满星，不考虑突破。强化个数指同类满强化EX装超过阈值则不强化，-1表示不限制，看消耗指观察消耗资源情况，实际不执行强化')
class ex_equip_enhance_up(Module):
    async def do_task(self, client: pcrclient):
        use_ex_equip = {ex_slot.serial_id: [unit.id, frame, ex_slot.slot]
                        for unit in client.data.unit.values() 
                        for frame, ex_slots in enumerate([unit.ex_equip_slot, unit.cb_ex_equip_slot], start=1)
                        for ex_slot in ex_slots if ex_slot.serial_id != 0}

        ex_equip_enhance_up_kind = self.get_config('ex_equip_enhance_up_kind')
        ex_equip_enhance_max_nun = self.get_config('ex_equip_enhance_max_num')
        ex_equip_enhance_view = self.get_config('ex_equip_enhance_view')

        consider_ex_equips = flow(client.data.ex_equips.values()) \
                .where(lambda ex: 
                       '粉' in ex_equip_enhance_up_kind and db.get_ex_equip_rarity(ex.ex_equipment_id) == 4 \
                or '会战金' in ex_equip_enhance_up_kind and db.get_ex_equip_rarity(ex.ex_equipment_id) == 3 and db.is_clan_ex_equip((eInventoryType.ExtraEquip, ex.ex_equipment_id)) \
                or '普通金' in ex_equip_enhance_up_kind and db.get_ex_equip_rarity(ex.ex_equipment_id) == 3 and not db.is_clan_ex_equip((eInventoryType.ExtraEquip, ex.ex_equipment_id)) \
                or '会战银' in ex_equip_enhance_up_kind and db.get_ex_equip_rarity(ex.ex_equipment_id) == 2 and db.is_clan_ex_equip((eInventoryType.ExtraEquip, ex.ex_equipment_id))) \
                .to_list()

        consider_ex_equips.sort(key=lambda ex: (ex.rank, ex.ex_equipment_id), reverse=True)

        ex_equips_max_star_cnt = Counter()

        enhanceup_equip_cnt = 0
        consume_equip_pt = 0
        cost_mana = 0
        for equip in consider_ex_equips:
            max_star = db.get_ex_equip_max_star(equip.ex_equipment_id, equip.rank)
            cur_star = db.get_ex_equip_star_from_pt(equip.ex_equipment_id, equip.enhancement_pt)
            if cur_star >= max_star:
                ex_equips_max_star_cnt[equip.ex_equipment_id] += 1
                continue
            if ex_equip_enhance_max_nun != -1 and ex_equips_max_star_cnt[equip.ex_equipment_id] >= ex_equip_enhance_max_nun:
                continue
            demand_pt = db.get_ex_equip_enhance_pt(equip.ex_equipment_id, equip.enhancement_pt, max_star)
            if not ex_equip_enhance_view and client.data.get_inventory(db.ex_pt) < demand_pt:
                self._log(f"强化PT不足{demand_pt}，无法强化EX装")
                break

            demand_mana = db.get_ex_equip_enhance_mana(equip.ex_equipment_id, equip.enhancement_pt, max_star)
            if not ex_equip_enhance_view and not await client.prepare_mana(demand_mana):
                self._log(f"mana数不足{demand_mana}，无法强化EX装")
                break

            enhanceup_equip_cnt += 1
            consume_equip_pt += demand_pt
            cost_mana += demand_mana

            ex_equips_max_star_cnt[equip.ex_equipment_id] += 1

            unit_id, frame, slot = use_ex_equip.get(equip.serial_id, [0, 0, 0])
            if ex_equip_enhance_view:
                continue
            await client.equipment_enhance_ex(
                unit_id=unit_id,
                serial_id=equip.serial_id,
                frame=frame,
                slot=slot,
                before_enhancement_pt=equip.enhancement_pt,
                after_enhancement_pt=equip.enhancement_pt + demand_pt,
                consume_gold=demand_mana,
                from_view=2,
                item_list=[
                    InventoryInfoPost(type = db.ex_pt[0], id = db.ex_pt[1], count = demand_pt)
                ],
                consume_ex_serial_id_list=[],
            )

        if enhanceup_equip_cnt:
            if ex_equip_enhance_view:
                self._log(f"需消耗{consume_equip_pt}强化PT和{cost_mana} mana来强化{enhanceup_equip_cnt}个EX装")
                self._log(f"当前强化PT {client.data.get_inventory(db.ex_pt)}, mana {client.data.get_inventory(db.mana)}")
            else:
                self._log(f"消耗了{consume_equip_pt}强化PT和{cost_mana}mana，强化了{enhanceup_equip_cnt}个EX装")
        else:
            raise SkipError("没有可强化的EX装")

@name('合成EX装')
@default(True)
@inttype('ex_equip_rank_max_num', '满突破个数', 5, list(range(-1, 51)))
@MultiChoiceConfig('ex_equip_rank_up_kind', '合成种类', [], ['粉', '会战金', '普通金', '会战银'])
@description('合成忽略已装备和锁定的EX装，满突破个数指同类满突破EX装超过阈值则不突破，-1表示不限制')
class ex_equip_rank_up(Module):
    async def do_task(self, client: pcrclient):
        use_ex_equip = {ex_slot.serial_id: [unit.id, frame, ex_slot.slot]
                        for unit in client.data.unit.values() 
                        for frame, ex_slots in enumerate([unit.ex_equip_slot, unit.cb_ex_equip_slot], start=1)
                        for ex_slot in ex_slots if ex_slot.serial_id != 0}

        ex_equip_rank_up_kind = self.get_config('ex_equip_rank_up_kind')
        ex_equip_rank_max_num = self.get_config('ex_equip_rank_max_num')

        consider_ex_equips = flow(client.data.ex_equips.values()) \
                .where(lambda ex: ex.protection_flag != 2) \
                .where(lambda ex: 
                       '粉' in ex_equip_rank_up_kind and db.get_ex_equip_rarity(ex.ex_equipment_id) == 4 \
                or '会战金' in ex_equip_rank_up_kind and db.get_ex_equip_rarity(ex.ex_equipment_id) == 3 and db.is_clan_ex_equip((eInventoryType.ExtraEquip, ex.ex_equipment_id)) \
                or '普通金' in ex_equip_rank_up_kind and db.get_ex_equip_rarity(ex.ex_equipment_id) == 3 and not db.is_clan_ex_equip((eInventoryType.ExtraEquip, ex.ex_equipment_id)) \
                or '会战银' in ex_equip_rank_up_kind and db.get_ex_equip_rarity(ex.ex_equipment_id) == 2 and db.is_clan_ex_equip((eInventoryType.ExtraEquip, ex.ex_equipment_id))) \
                .to_list()

        zero_rank_ex = flow(consider_ex_equips) \
                    .where(lambda ex: ex.serial_id not in use_ex_equip and ex.rank == 0) \
                    .group_by(lambda ex: ex.ex_equipment_id) \
                    .to_dict(lambda ex: ex.key, lambda ex: ex.to_list())

        ex_equips_max_rank_cnt = Counter(flow(client.data.ex_equips.values()) \
                .where(lambda ex: ex.rank == db.get_ex_equip_max_rank(ex.ex_equipment_id)) \
                .group_by(lambda ex: ex.ex_equipment_id) \
                .to_dict(lambda ex: ex.key, lambda ex: ex.count()))

        rankup_equip_cnt = 0
        consume_equip_cnt = 0
        cost_mana = 0
        for equip in consider_ex_equips:
            if equip.serial_id not in client.data.ex_equips:
                continue
            max_rank = db.get_ex_equip_max_rank(equip.ex_equipment_id)
            if equip.rank >= max_rank:
                continue
            if ex_equip_rank_max_num != -1 and ex_equips_max_rank_cnt[equip.ex_equipment_id] >= ex_equip_rank_max_num:
                continue
            demand = max_rank - equip.rank
            use_series = flow(zero_rank_ex.get(equip.ex_equipment_id, [])) \
                .where(lambda ex: ex.serial_id != equip.serial_id 
                       and ex.serial_id in client.data.ex_equips 
                       and client.data.ex_equips[ex.serial_id].rank == 0) \
                .take(demand) \
                .select(lambda ex: ex.serial_id) \
                .to_list()

            if use_series:
                rankup_equip_cnt += 1
                consume_equip_cnt += len(use_series)
                final_rank = equip.rank + len(use_series)
                mana = db.get_ex_equip_rankup_cost(equip.ex_equipment_id, equip.rank, final_rank)
                cost_mana += mana
                if not await client.prepare_mana(mana):
                    self._log(f"mana数不足{mana}，无法合成EX装")
                    break
                unit_id, frame, slot = use_ex_equip.get(equip.serial_id, [0, 0, 0])
                await client.equipment_rankup_ex(
                    serial_id=equip.serial_id,
                    unit_id=unit_id,
                    frame=frame,
                    slot=slot,
                    before_rank=equip.rank,
                    after_rank=final_rank,
                    consume_gold=mana,
                    from_view=2,
                    item_list=[],
                    consume_ex_serial_id_list=use_series
                )
                if final_rank == max_rank:
                    ex_equips_max_rank_cnt[equip.ex_equipment_id] += 1


        if rankup_equip_cnt:
            self._log(f"消耗了{consume_equip_cnt}个零星EX装和{cost_mana}mana，合成了{rankup_equip_cnt}个EX装")
        else:
            raise SkipError("没有可合成的EX装")


@name('EX状态保存/恢复')
@default(False)
@singlechoice('ex_equip_state_action', '行为', '保存', ['保存', '恢复'])
@description('保存或恢复所有角色当前穿戴的普通EX装备状态。不影响账号配置，恢复时只处理有差异的部分，不会全部卸载。')
class ex_equip_state(Module):
    cache_key = 'state'

    @staticmethod
    def normal_ex_equip_state(client: pcrclient):
        return {
            str(unit_id): {str(ex_slot.slot): ex_slot.serial_id for ex_slot in unit.ex_equip_slot}
            for unit_id, unit in client.data.unit.items()
        }

    @staticmethod
    def group_ex_equip_changes(changes):
        grouped = {}
        for unit_id, slot, serial_id in changes:
            grouped.setdefault(unit_id, []).append(ExtraEquipChangeSlot(slot=slot, serial_id=serial_id))
        return [ExtraEquipChangeUnit(unit_id=unit_id, ex_equip_slot=slots, cb_ex_equip_slot=None) for unit_id, slots in grouped.items()]

    async def do_task(self, client: pcrclient):
        action = self.get_config('ex_equip_state_action')
        if action == '保存':
            await self.save_state(client)
        elif action == '恢复':
            await self.restore_state(client)
        else:
            raise AbortError(f"未知操作{action}")

    async def save_state(self, client: pcrclient):
        state = self.normal_ex_equip_state(client)
        equipped_cnt = sum(1 for slots in state.values() for serial_id in slots.values() if serial_id)
        unit_cnt = sum(1 for slots in state.values() if any(slots.values()))
        self.save_cache(self.cache_key, state)
        self._log(f"已保存{unit_cnt}个角色的{equipped_cnt}件普通EX装备状态")

    async def restore_state(self, client: pcrclient):
        state = self.find_cache(self.cache_key)
        if not state:
            raise AbortError("未找到已保存的EX装备状态，请先执行保存")

        current_state = self.normal_ex_equip_state(client)
        current_position = {
            serial_id: (int(unit_id), int(slot))
            for unit_id, slots in current_state.items()
            for slot, serial_id in slots.items()
            if serial_id
        }

        remove_changes = []
        apply_changes = []
        skipped_missing = []
        touched = set()

        for unit_id in sorted(state.keys(), key=int):
            if unit_id not in current_state:
                continue
            for slot in sorted(state[unit_id].keys(), key=int):
                if slot not in current_state[unit_id]:
                    continue
                target_serial_id = state[unit_id][slot] or 0
                current_serial_id = current_state[unit_id][slot] or 0
                slot_no = int(slot)
                if current_serial_id == target_serial_id:
                    continue
                if target_serial_id and target_serial_id not in client.data.ex_equips:
                    skipped_missing.append(target_serial_id)
                    continue
                if target_serial_id and target_serial_id in current_position:
                    occupy_unit_id, occupy_slot = current_position[target_serial_id]
                    if occupy_unit_id != int(unit_id) or occupy_slot != slot_no:
                        key = (occupy_unit_id, occupy_slot)
                        if key not in touched:
                            remove_changes.append((occupy_unit_id, occupy_slot, 0))
                            touched.add(key)
                apply_changes.append((int(unit_id), slot_no, target_serial_id))

        if skipped_missing:
            skipped = ', '.join(map(str, sorted(set(skipped_missing))))
            self._warn(f"跳过{len(set(skipped_missing))}件已不存在的EX装备(serial_id: {skipped})")

        if not remove_changes and not apply_changes:
            raise SkipError("当前普通EX装备状态与保存状态一致")

        if remove_changes:
            await client.unit_equip_ex(self.group_ex_equip_changes(remove_changes))
        if apply_changes:
            await client.unit_equip_ex(self.group_ex_equip_changes(apply_changes))

        self._log(f"恢复了{len(apply_changes)}个普通EX装备槽位")


@name('卸下EX装备')
@default(True)
@singlechoice('remove_ex_equip_scope', '卸下范围', '会战EX', ['普通EX', '会战EX', '全部EX'])
@description('按所选范围卸下所有角色的EX装备，自动跳过会战CD中的装备。')
class remove_ex_equip(Module):
    async def do_task(self, client: pcrclient):
        scope = self.get_config('remove_ex_equip_scope')
        ex_cnt = 0
        cb_ex_cnt = 0
        unit_cnt = 0
        no_remove_for_forbidden = 0
        for unit_id in client.data.unit:
            unit = client.data.unit[unit_id]
            exchange_list = []
            cb_exchange_list = []
            if scope in ['普通EX', '全部EX']:
                for ex_equip in unit.ex_equip_slot or []:
                    if ex_equip.serial_id:
                        exchange_list.append(ExtraEquipChangeSlot(slot=ex_equip.slot, serial_id=0))
            if scope in ['会战EX', '全部EX']:
                for ex_equip in unit.cb_ex_equip_slot or []:
                    if not ex_equip.serial_id:
                        continue
                    if ex_equip.serial_id in client.data.user_clan_battle_ex_equip_restriction:
                        no_remove_for_forbidden += 1
                    else:
                        cb_exchange_list.append(ExtraEquipChangeSlot(slot=ex_equip.slot, serial_id=0))

            if exchange_list or cb_exchange_list:
                await client.unit_equip_ex([ExtraEquipChangeUnit(
                    unit_id=unit_id,
                    ex_equip_slot=exchange_list or None,
                    cb_ex_equip_slot=cb_exchange_list or None)])
                unit_cnt += 1
                ex_cnt += len(exchange_list)
                cb_ex_cnt += len(cb_exchange_list)

        if not unit_cnt:
            if no_remove_for_forbidden:
                raise SkipError(f"剩余{no_remove_for_forbidden}件会战EX装备均因会战CD无法卸下")
            raise SkipError("所有EX装备均已卸下")

        msg = []
        if ex_cnt:
            msg.append(f"{ex_cnt}件普通EX装备")
        if cb_ex_cnt:
            msg.append(f"{cb_ex_cnt}件会战EX装备")
        skipped = f"（另有{no_remove_for_forbidden}件会战EX装备因会战CD未卸下）" if no_remove_for_forbidden else ""
        self._log(f"卸下了{unit_cnt}个角色的{'、'.join(msg)}{skipped}")


@name('EX装战力最高搭配')
@default(True)
@description('理论最优，执行装备将撤下所有EX装备，然后再进行最优搭配')
@booltype('ex_equip_power_maximun_do', '执行装备', False)
class ex_equip_power_maximun(Module):
    async def do_task(self, client: pcrclient):
        st = "st"
        ed = "ed"
        edges = []
        read_story = set(client.data.read_story_ids)
        coefficient = db.unit_status_coefficient[1]
        for unit_id in client.data.unit:
            unit_node = f"u{unit_id}"
            edges.append((st, unit_node, 3, 0))

            unit_attr = db.calc_unit_attribute(client.data.unit[unit_id], read_story, client.data.ex_equips, exclude_ex_equip = True)

            slot_data = db.unit_ex_equipment_slot[unit_id]
            for slot_id, ex_category in enumerate([slot_data.slot_category_1, slot_data.slot_category_2, slot_data.slot_category_3], start=1):
                unit_slot_node = f"{unit_node}k{slot_id}"
                edges.append((unit_node, unit_slot_node, 1, 0))
                ex_equip_group_by_star = flow(client.data.ex_equips.values()) \
                        .where(lambda ex: ex_category == db.ex_equipment_data[ex.ex_equipment_id].category) \
                        .group_by(lambda ex: db.get_ex_equip_star_from_pt(ex.ex_equipment_id, ex.enhancement_pt)) \
                        .to_dict(lambda ex: ex.key, lambda ex: ex.to_list())
                for star in ex_equip_group_by_star:
                    consider_ex = set()
                    for ex in ex_equip_group_by_star[star]:
                        if db.get_ex_equip_rarity(ex.ex_equipment_id) == 5:
                            ex_node = f"r{ex.serial_id}"
                        else:
                            if ex.ex_equipment_id in consider_ex:
                                continue
                            consider_ex.add(ex.ex_equipment_id)
                            ex_node = f"e{ex.ex_equipment_id}s{star}"

                        attr = db.ex_equipment_data[ex.ex_equipment_id].get_unit_attribute(star, ex.sub_status)
                        bonus = unit_attr.ex_equipment_mul(attr).ceil()
                        power = int(bonus.get_power(coefficient) + 0.5)
                        edges.append((unit_slot_node, ex_node, 1, -power))

        rainbow_serial_ids = set()
        for ex in client.data.ex_equips.values():
            if db.get_ex_equip_rarity(ex.ex_equipment_id) == 5:
                ex_node = f"r{ex.serial_id}"
                edges.append((ex_node, ed, 1, 0))
                rainbow_serial_ids.add(ex.serial_id)

        ex_equips_group_by_id_star = flow(client.data.ex_equips.values()) \
                .where(lambda ex: db.get_ex_equip_rarity(ex.ex_equipment_id) != 5) \
                .group_by(lambda ex: (ex.ex_equipment_id, db.get_ex_equip_star_from_pt(ex.ex_equipment_id, ex.enhancement_pt))) \
                .to_dict(lambda ex: ex.key, lambda ex: ex.count())
        for (ex_id, star) in ex_equips_group_by_id_star:
            ex_node = f"e{ex_id}s{star}"
            edges.append((ex_node, ed, ex_equips_group_by_id_star[(ex_id, star)], 0))
        min_cost, strategy = ex_equip_power_max_cost_flow(edges, st, ed)
        self._log(f"最大战力提升：{-min_cost}")

        slot_strategy = []
        for u, v, flow_num in strategy:
            if u == st or v == ed or flow_num == 0 or u.startswith("u") and v.startswith("u"):
                continue
            unit_id = int(u[1:u.index('k')])
            slot_id = int(u[u.index('k') + 1:])

            if v.startswith("r"):
                serial_id = int(v[1:])
                ex_equip = client.data.ex_equips[serial_id]
                ex_equipment_id = ex_equip.ex_equipment_id
                star = db.get_ex_equip_star_from_pt(ex_equipment_id, ex_equip.enhancement_pt)
                slot_strategy.append((unit_id, slot_id, ex_equipment_id, star, serial_id))
            else:
                ex_equipment_id = int(v[1:v.index('s')])
                star = int(v[v.index('s') + 1:])
                slot_strategy.append((unit_id, slot_id, ex_equipment_id, star, None))

        slot_strategy = flow(slot_strategy) \
                .group_by(lambda x: x[0]) \
                .to_dict(lambda x: x.key, lambda x: x.to_list())
        do_equip = self.get_config('ex_equip_power_maximun_do')
        if do_equip:
            cnt = 0
            for unit_id in client.data.unit:
                unit = client.data.unit[unit_id]
                exchange_list = []
                for ex_slot in unit.ex_equip_slot:
                    if ex_slot.serial_id != 0:
                        exchange_list.append(ExtraEquipChangeSlot(slot=ex_slot.slot, serial_id=0))
                if exchange_list:
                    cnt += 1
                    await client.unit_equip_ex([ExtraEquipChangeUnit(
                            unit_id=unit_id, 
                            ex_equip_slot=exchange_list[:len(unit.ex_equip_slot)],
                            cb_ex_equip_slot=None)])
            if cnt:
                self._log(f"撤下了{cnt}个角色的EX装备")

            use_series_set = set()
            for unit_id in slot_strategy:
                unit = client.data.unit[unit_id]
                exchange_list = []
                for (_, slot, ex_equipment_id, star, serial_id) in slot_strategy[unit_id]:
                    if serial_id is not None:
                        if serial_id in use_series_set:
                            self._warn(f"彩装{db.get_ex_equip_name(ex_equipment_id)}(serial:{serial_id})已被使用")
                            continue
                        use_series_set.add(serial_id)
                        exchange_list.append(ExtraEquipChangeSlot(slot=slot, serial_id=serial_id))
                    else:
                        ex_candidates = flow(client.data.ex_equips.values()) \
                                .where(lambda ex: ex.ex_equipment_id == ex_equipment_id and db.get_ex_equip_star_from_pt(ex.ex_equipment_id, ex.enhancement_pt) == star) \
                                .where(lambda ex: ex.serial_id not in use_series_set) \
                                .to_list()
                        if not ex_candidates:
                            self._warn(f"无{db.get_ex_equip_name(ex_equipment_id)}★{star}，无法装备")
                            continue
                        ex_to_equip = ex_candidates[0]
                        use_series_set.add(ex_to_equip.serial_id)
                        exchange_list.append(ExtraEquipChangeSlot(slot=slot, serial_id=ex_to_equip.serial_id))
                if exchange_list:
                    await client.unit_equip_ex([ExtraEquipChangeUnit(
                            unit_id=unit_id, 
                            ex_equip_slot=exchange_list,
                            cb_ex_equip_slot=None)])

        for unit_id in slot_strategy:
            msg = []
            for (_, slot, ex_equipment_id, star, serial_id) in slot_strategy[unit_id]:
                name = db.get_ex_equip_name(ex_equipment_id)
                if serial_id is not None:
                    sub_str = db.get_ex_equip_sub_status_str(ex_equipment_id, client.data.ex_equips[serial_id].sub_status or [])
                    msg.append(f"{name}★{star}({sub_str})")
                else:
                    msg.append(f"{name}★{star}")
            msg = ','.join(msg)
            self._log(f"{db.get_unit_name(unit_id)} 装备 {msg}")
