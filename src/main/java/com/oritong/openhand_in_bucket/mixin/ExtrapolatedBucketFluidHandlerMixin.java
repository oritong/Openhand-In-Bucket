package com.oritong.openhand_in_bucket.mixin;

import net.minecraftforge.fluids.FluidStack;
import net.minecraftforge.fluids.capability.IFluidHandler;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Overwrite;
import org.spongepowered.asm.mixin.Pseudo;

@Pseudo
@Mixin(targets = "vazkii.botania.forge.CapabilityUtil$ExtrapolatedBucketFluidHandler", remap = false)
public abstract class ExtrapolatedBucketFluidHandlerMixin {
    private static final int OPENHAND_IN_BUCKET$TANKS = 9;

    public int getTanks() {
        return OPENHAND_IN_BUCKET$TANKS;
    }

    public FluidStack getFluidInTank(int tank) {
        return FluidStack.EMPTY;
    }

    public int getTankCapacity(int tank) {
        return Integer.MAX_VALUE;
    }

    public boolean isFluidValid(int tank, FluidStack stack) {
        return true;
    }

    /**
     * @author oritong
     * @reason Let the void bucket accept the full offered fluid amount.
     */
    @Overwrite(remap = false)
    public int fill(FluidStack resource, IFluidHandler.FluidAction action) {
        return resource.isEmpty() ? 0 : resource.getAmount();
    }
}
