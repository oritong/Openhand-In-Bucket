package com.oritong.openhand_in_bucket;

import net.minecraft.resources.ResourceLocation;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.event.AttachCapabilitiesEvent;
import net.minecraftforge.eventbus.api.EventPriority;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

@Mod(OpenHandInBucket.MOD_ID)
@Mod.EventBusSubscriber(modid = OpenHandInBucket.MOD_ID)
public final class OpenHandInBucket {
    public static final String MOD_ID = "openhand_in_bucket";
    private static final ResourceLocation OPEN_BUCKET = new ResourceLocation("botania", "open_bucket");
    private static final ResourceLocation BOTANIA_HANDLER = new ResourceLocation("botania", "open_bucket");

    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void attachOpenBucketFluidHandler(AttachCapabilitiesEvent<ItemStack> event) {
        ItemStack stack = event.getObject();
        if (!BuiltInRegistries.ITEM.getKey(stack.getItem()).equals(OPEN_BUCKET)
                || event.getCapabilities().containsKey(BOTANIA_HANDLER)) {
            return;
        }

        event.addCapability(id("open_bucket_fluid"), new OpenBucketFluidHandler(stack));
    }

    public static ResourceLocation id(String name) {
        return new ResourceLocation(MOD_ID, name);
    }
}
