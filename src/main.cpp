#include <Geode/Geode.hpp>
#include <Geode/modify/MenuLayer.hpp>

using namespace geode::prelude;

class $modify(GDStreamMenuLayer, MenuLayer) {
    bool init() {
        if (!MenuLayer::init()) {
            return false;
        }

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
        FLAlertLayer::create(
            "GD Stream",
            "Welcome to GD Stream!<cr><cy>Direct streaming is being built.</c><cr><cr>"
            "The next step is the native capture and encoder engine. "
            "This prototype does not send a live stream yet.",
            "OK"
        )->show();
    }
};
