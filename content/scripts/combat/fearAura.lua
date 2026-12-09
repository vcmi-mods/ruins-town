local Base = require("battleEvent/battleEvent")
local Script = setmetatable({}, {__index = Base})
Script.__index = Script
function Script:descriptor(unit)
    return {
        type = "FEARFUL", val = self.val, duration = "ONE_BATTLE",
        sourceType = "OTHER", sourceID = "ruinsFearAura_" .. tostring(unit:unitID()),
        stacking = "ruinsFearAura", propagator = "BATTLE_WIDE",
        propagationUpdater = "BONUS_OWNER_UPDATER",
        limiters = { "OPPOSITE_SIDE", {type = "HAS_ANOTHER_BONUS_LIMITER", bonusType = "LIVING"} }
    }
end
function Script:refresh(server, battle, unit)
    if (self.val or 0) <= 0 then return end
    local descriptor = self:descriptor(unit)
    -- The propagated aura is not visible to its own bearer due to OPPOSITE_SIDE.
    -- Build an exact removal descriptor, not a query for the bearer's effective FEARFUL.
    local list = unit:getBonuses({type="FEARFUL"}):filter(function(_) return false end)
    server:removeUnitBonuses(battle, unit, list:withBonuses({descriptor}))
    if unit:isAlive() then
        server:addUnitBonus(battle, unit, descriptor, true)
    end
end
function Script:onBattleSetup(server, battle, unit, other) self:refresh(server, battle, unit) end
function Script:onDeath(server, battle, unit, other) self:refresh(server, battle, unit) end
function Script:onRoundStart(server, battle, unit, other) self:refresh(server, battle, unit) end
function Script:onActionFinished(server, battle, unit, other) self:refresh(server, battle, unit) end
return Script
