#include <Geode/Geode.hpp>
#include <Geode/modify/MenuLayer.hpp>
#include <Geode/utils/NodeIDs.hpp>
#include <EncoderAPI.hpp>

using namespace geode::prelude;

class $modify(GDStreamMenuLayer, MenuLayer) {
    bool init() {
        if (!MenuLayer::init()) {
            return false;
        }

        // Node IDs makes this lookup stable across other menu modifications.
        NodeIDs::provideFor(this);
        auto menu = this->getChildByID("bottom-menu");
        if (!menu) {
            log::warn("GD Stream: bottom-menu was not found");
            return true;
        }

        auto sprite = CCSprite::createWithSpriteFrameName("GJ_playBtn2_001.png");
        if (!sprite) {
            sprite = CCSprite::createWithSpriteFrameName("GJ_infoIcon_001.png");
        }
        if (!sprite) {
            log::warn("GD Stream: could not create menu button sprite");
            return true;
        }

        auto button = CCMenuItemSpriteExtra::create(
            sprite,
            this,
            menu_selector(GDStreamMenuLayer::onGDStream)
        );
        button->setID("gd-stream-button"_spr);
        menu->addChild(button);
        menu->updateLayout();

        return true;
    }

    void onGDStream(CCObject*) {
        auto apiVersion = encoder::getAPIVersion();
        if (apiVersion.isErr()) {
            FLAlertLayer::create(
                "GD Stream",
                "Encoder API was not found or could not be reached.<cr><cr>"
                "Install and enable <cy>voidcat.encoder-api</c>, then restart Geometry Dash.",
                "OK"
            )->show();
            return;
        }

        auto version = apiVersion.unwrap();
        auto url = Mod::get()->getSettingValue<std::string>("stream-url");
        auto width = Mod::get()->getSettingValue<int>("stream-width");
        auto height = Mod::get()->getSettingValue<int>("stream-height");
        auto fps = Mod::get()->getSettingValue<int>("stream-fps");
        auto bitrate = Mod::get()->getSettingValue<int>("stream-bitrate");

        log::info(
            "GD Stream connected to Encoder API v{} ({}x{} @ {} FPS, {} bps)",
            version, width, height, fps, bitrate
        );

        FLAlertLayer::create(
            "GD Stream",
            fmt::format(
                "Encoder API <cg>v{}</c> detected!<cr><cr>"
                "Configured output: <cy>{}x{} @ {} FPS</c><cr>"
                "Video bitrate: <cy>{} bps</c><cr><cr>"
                "Server URL: <cy>{}</c><cr><cr>"
                "The API connection is available, but gameplay capture, audio capture, "
                "stream-key entry, and actual encoding/output backends are still in development. "
                "This build does not broadcast yet.",
                version, width, height, fps, bitrate, url
            ).c_str(),
            "OK"
        )->show();
    }
};
